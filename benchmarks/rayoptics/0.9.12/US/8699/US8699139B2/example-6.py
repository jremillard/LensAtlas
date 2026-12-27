"""US8699139B2/example-6: telephoto lens, 17 elements, 123.368 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 123.368 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (405.041, 9.097, (1.80611, 40.73)),  # 1
    (156.417, 3.728, None),
    (155.618, 24.748, (1.618, 63.39)),
    (-857.374, 6.801, None),
    (186.181, 12.0, (1.48749, 70.44)),  # 5
    (309.654, 113.675, None),
    (256.321, 3.0, (1.497, 81.6)),
    (59.703, 17.391, None),
    (-234.063, 4.091, (1.43875, 94.93)),
    (91.678, 2.551, None),  # 10
    (76.247, 6.003, (1.7859, 43.93)),
    (128.8, 12.667, None),
    (-70.916, 3.0, (1.62588, 35.74)),
    (748.04, 7.638, None),
    (7853.503, 6.743, (1.883, 40.8)),  # 15
    (-97.25, 5.274, None),
    (-80.11, 3.0, (1.56732, 42.84)),
    (374.88, 7.129, None),
    (-171.097, 5.037, (1.834, 37.34)),
    (-120.06, 2.5, None),  # 20
    (180.013, 5.813, (1.834, 37.34)),
    (-279.425, 2.446, None),
    (0.0, 65.629, None),  # 23: stop
    (-103.526, 3.0, (1.7859, 43.93)),
    (145.622, 3.452, None),  # 25
    (294.044, 9.82, (1.43875, 94.93)),
    (-92.393, 0.1, None),
    (103.897, 12.666, (1.497, 81.6)),
    (-188.849, 15.062, None),
    (137.442, 4.5, (1.7859, 43.93)),  # 30
    (73.471, 3.541, None),
    (85.544, 10.0, (1.497, 81.6)),
    (-414.097, 20.158, None),
    (278.849, 10.0, (1.497, 81.6)),
    (-284.343, 26.089, None),  # 35
    (0.0, 116.5, (1.5168, 64.19)),
    (0.0, 5.0, None),
    (0.0, 3.0, (1.48749, 70.44)),
    (0.0, 0.5, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
