"""US9638890B2/example-5: wide-angle lens, 10 elements, 4.096 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 4.096 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.08156, 2.504, (1.51633, 64.14)),  # 1
    (149.89535, 0.122, None),
    (16.89654, 1.82, (1.80518, 25.42)),
    (5.58217, 3.206, None),
    (-149.51251, 0.8, (1.62041, 60.29)),  # 5
    (6.55509, 4.179, None),
    (40.75878, 5.01, (1.48749, 70.24)),
    (9.37897, 4.5, (1.8061, 33.27)),
    (-25.05255, 3.179, None),
    (0.0, 1.474, None),  # 10: stop
    (72.98676, 3.968, (1.48749, 70.24)),
    (-5.7642, 0.8, (1.84666, 23.78)),
    (-14.45572, 0.2, None),
    (19.07047, 2.805, (1.71299, 53.87)),
    (-26.89149, 0.1, None),  # 15
    (12.02229, 0.872, (1.90366, 31.31)),
    (6.0789, 2.796, (1.497, 81.54)),
    (-48.38604, 5.0, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.1, None),  # 20
    (0.0, 0.4, (1.51633, 64.14)),
    (0.0, 2.339, None),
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
