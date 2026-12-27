"""US11009676B2/example-4: telephoto lens, 9 elements, 48.512 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 48.512 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.58357, 4.283, (1.7725, 49.6)),  # 1
    (177.00608, 0.2, None),
    (17.68049, 4.135, (1.618, 63.33)),
    (139.41731, 0.81, (1.58144, 40.75)),
    (12.64057, 3.96, None),  # 5
    (0.0, 6.622, None),  # 6: stop
    (-18.91744, 0.81, (1.60342, 38.03)),
    (21.15389, 5.846, (1.618, 63.33)),
    (-26.7295, 0.2, None),
    (364.10127, 2.871, (1.85026, 32.27)),  # 10
    (-57.09427, 0.1, None),
    (-96.19095, 1.0, (1.51742, 52.43)),
    (24.56826, 8.855, None),
    (25.90085, 6.874, (1.618, 63.33)),
    (-34.66855, 5.437, None),  # 15
    (-22.50359, 1.0, (1.51742, 52.43)),
    (-3450517.22686, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.356, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
