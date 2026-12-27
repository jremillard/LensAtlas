"""US12791833B2/example-11: camera lens, 11 elements, 8.23 mm, f/5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4445, 1.2741, (1.95375, 32.32)),  # 1
    (5.4447, 1.4197, None),
    (17.9765, 1.0, (1.95375, 32.32)),
    (7.5935, 1.0201, None),
    (-76.7417, 1.0098, (1.59522, 67.73)),  # 5
    (6.1781, 3.5243, (1.8515, 40.78)),
    (-14.2078, 0.0999, None),
    (12.502, 1.0002, (1.497, 81.54)),
    (3.6118, 0.8849, None),
    (5.2994, 2.0074, (1.8515, 40.78)),  # 10
    (7.9428, 1.255, None),
    (0.0, 0.4998, None),  # 12: stop
    (232.0857, 2.4626, (1.72916, 54.68)),
    (-7.0088, 0.4415, None),
    (25.762, 0.9998, (1.80809, 22.76)),  # 15
    (8.1509, 1.3376, None),
    (15.2772, 4.2508, (1.497, 81.54)),
    (-6.9194, 0.7498, (1.89286, 20.36)),
    (-13.0367, 2.4647, None),
    (58.1807, 2.4449, (1.89286, 20.36)),  # 20
    (-33.917, 0.0, None),
    (0.0, 1.5, (1.51633, 64.14)),
    (0.0, 6.1598, None),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
