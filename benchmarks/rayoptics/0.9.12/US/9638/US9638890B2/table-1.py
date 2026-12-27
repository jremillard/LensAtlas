"""US9638890B2/table-1: wide-angle lens, 11 elements, 4.09 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.09 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.33324, 2.89, (1.5168, 64.2)),  # 1
    (53.76621, 0.1, None),
    (16.66871, 1.0, (1.71299, 53.87)),
    (7.08951, 2.69, None),
    (19.08279, 0.82, (1.71299, 53.87)),  # 5
    (6.13314, 3.47, None),
    (-12.37312, 4.1, (1.48749, 70.24)),
    (-22.8016, 0.15, None),
    (26.76491, 0.82, (1.48749, 70.24)),
    (8.8636, 1.09, None),  # 10
    (24.23688, 3.11, (1.834, 37.16)),
    (-24.23688, 5.59, None),
    (0.0, 2.14, None),  # 13: stop
    (-28.29463, 1.96, (1.744, 44.79)),
    (-10.43002, 0.1, None),  # 15
    (54.56991, 2.74, (1.48749, 70.24)),
    (-7.744, 1.22, (1.84666, 23.78)),
    (-19.35499, 0.11, None),
    (11.75932, 2.43, (1.90366, 31.31)),
    (7.515, 3.21, (1.497, 81.54)),  # 20
    (-20.81916, 6.77, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.996, None),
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
