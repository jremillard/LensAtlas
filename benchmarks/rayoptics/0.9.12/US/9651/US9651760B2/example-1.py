"""US9651760B2/example-1: telephoto lens, 12 elements, 100 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 100 / 1.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (400.3424, 6.7438, (1.48749, 70.24)),  # 1
    (-168.2879, 0.3929, None),
    (61.6551, 10.2699, (1.43875, 94.94)),
    (-136.3968, 1.7393, (1.8061, 40.93)),
    (496.9335, 1.4187, None),  # 5
    (46.215, 7.6391, (1.816, 46.62)),
    (30.1158, 8.3276, (1.497, 81.54)),
    (514.9436, 2.29, None),
    (-210.8993, 2.7831, (1.84666, 23.88)),
    (-106.8861, 5.8171, (1.59522, 67.73)),  # 10
    (36.5648, 10.41, None),
    (0.0, 1.6665, None),  # 12: stop
    (31.9856, 6.1569, (1.883, 40.76)),
    (21.3768, 8.174, (1.59522, 67.73)),
    (-100.3293, 2.1109, None),  # 15
    (52.742, 4.8045, (1.84666, 23.88)),
    (105.3092, 8.0876, (1.883, 40.76)),
    (16.3508, 8.3325, None),
    (19.7037, 8.3324, (1.48749, 70.24)),
    (41.1981, 12.6433, None),  # 20
    (0.0, 1.111, (1.51633, 64.14)),
    (0.0, 4.0962, None),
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
