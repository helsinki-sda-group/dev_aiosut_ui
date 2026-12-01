# Imports and requirements
python -m pip install -r "requirements.txt"

# Python filepath for SUMO
export PYTHONPATH="$SUMO_HOME/tools:$PYTHONPATH"

# Run the simulation
# python -c 'import ./utils/helpers as uh; uh.run_simulation()'

# Alternatively, aggregate results from the existing XML files
# python -m utils.aggregate_outputs_cli \
#   --sumo-net-path "simulation/scenarios/vihdintie/vihdintie_trimmed.net.xml" \
#   --sumo-xml-folder "simulation/scenarios/vihdintie/regular_autumn_weekday/baseline" \
#   --resolution-mins 1 \
#   --erase-xml # be careful with this option, it will delete the XML files after aggregation

# Run the visualization app (default mode: --edge)
python -m new_app

# Run the visualization app in cell mode (AQ and livability metrics are visualized in separate cells)
python -m new_app --cell

# Run the visualization app in cell mode (inactive livability priority selector is shown)
python -m new_app --cell --show-liv

# Run the visualization app in cell mode and visualize the concentrations 
# (file concentration_results_cells.csv should be available)
python -m new_app --show-liv --cell --concentration

# Finally, click on the link in the terminal output!