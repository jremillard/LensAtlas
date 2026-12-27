"""US11086101B2/example-1: wide-angle lens, 11 elements, 6.235 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 6.235 / 1.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.13694, 3.467, (1.51633, 64.14)),  # 1
    (124.45732, 0.2, None),
    (23.0364, 1.3, (1.8919, 37.13)),
    (7.31853, 3.712, None),
    (-135.32806, 1.1, (1.89201, 38.8)),  # 5
    (11.22917, 3.748, None),
    (14.46206, 4.102, (1.7086, 44.63)),
    (-21.79582, 0.2, None),
    (43.5763, 0.9, (1.82909, 45.09)),
    (9.33435, 1.07, None),  # 10
    (25.47988, 2.253, (1.83363, 23.32)),
    (-54.41039, 4.616, None),
    (0.0, 5.5, None),  # 13: stop
    (24.76426, 3.0, (1.65764, 58.62)),
    (-19.26604, 0.2, None),  # 15
    (25.53764, 0.92, (1.79229, 25.39)),
    (10.82997, 0.776, None),
    (21.25506, 5.01, (1.7267, 55.17)),
    (-8.94484, 0.9, (1.83814, 26.53)),
    (-48.45378, 0.805, None),  # 20
    (62.60746, 2.3, (1.80783, 47.22)),
    (-72.15691, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.513, None),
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
