"""US12791833B2/example-1: camera lens, 11 elements, 6.27 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 6.27 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.8495, 0.9998, (1.84666, 23.78)),  # 1
    (4.6897, 1.0832, None),
    (11.2206, 0.9998, (1.83481, 42.74)),
    (5.4071, 1.1273, None),
    (-36.554, 1.0098, (1.497, 81.54)),  # 5
    (5.424, 2.9602, (1.8919, 37.13)),
    (-15.3513, 0.0998, None),
    (26.2012, 0.9998, (1.8044, 39.58)),
    (3.7356, 0.3369, None),
    (7.6924, 1.8038, (1.89286, 20.36)),  # 10
    (0.0, 1.2935, None),
    (0.0, 0.0998, None),  # 12: stop
    (16.6504, 2.2359, (1.7725, 49.6)),
    (-5.6626, 1.055, None),
    (-14.457, 0.9999, (1.89286, 20.36)),  # 15
    (7.1738, 0.2369, None),
    (16.3518, 4.4954, (1.497, 81.54)),
    (-3.9283, 0.7498, (1.89286, 20.36)),
    (-5.8624, 2.2519, None),
    (20.6611, 2.2314, (1.95906, 17.47)),  # 20
    (-63.2423, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 4.8742, None),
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
