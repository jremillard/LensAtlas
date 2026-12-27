"""US9405106B2/example-2: camera lens, 14 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.67297, 0.19546, (1.72916, 54.68)),  # 1
    (7.653443, 0.00238, None),
    (1.105497, 0.19045, (1.80001, 25.88)),
    (0.585996, 0.14025, None),
    (0.871627, 0.04761, (1.5291, 75.52)),  # 5
    (0.448361, 0.05483, None),
    (0.508067, 0.19045, (1.79999, 25)),
    (0.682492, 0.07251, None),
    (3.216995, 0.04761, (1.47999, 82.14)),
    (0.463854, 0.13442, None),  # 10
    (-0.637649, 0.2099, (1.80001, 48)),
    (-0.551174, 0.01695, None),
    (-0.485594, 0.11359, (1.61266, 36.73)),
    (-0.977088, 0.00238, None),
    (1.252631, 0.33352, (1.497, 81.54)),  # 15
    (-0.501355, 0.04761, (1.75001, 44.35)),
    (-0.687163, 0.17316, None),
    (0.0, 0.36651, None),  # 18: stop
    (-66.061965, 0.15518, (1.497, 81.54)),
    (-0.55876, 0.0357, (1.804, 46.58)),  # 20
    (-1.134912, 0.29605, None),
    (1.383731, 0.10962, (1.497, 81.54)),
    (406.379062, 0.04638, None),
    (2.012916, 0.04761, (1.85001, 37.3)),
    (0.876393, 0.31139, None),  # 25
    (1.114441, 0.21602, (1.69931, 46.97)),
    (-5.467531, 0.23806, None),
    (0.0, 0.05475, (1.51633, 64.14)),
    (0.0, 0.34727, None),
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
