"""US9638891B2/example-3: camera lens, 8 elements, 12.03 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 12.03 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.73263, 3.24, (1.5168, 64.2)),  # 1
    (-51.73263, 0.29, None),
    (10.59107, 2.38, (1.48749, 70.24)),
    (6.08406, 5.73, None),
    (-7.03789, 0.94, (1.52249, 59.83)),  # 5
    (22.21004, 0.61, None),
    (0.0, 5.2, (1.71299, 53.87)),
    (-12.4897, 1.51, None),
    (0.0, 1.83, None),  # 9: stop
    (228.26091, 4.13, (1.71299, 53.87)),  # 10
    (-10.765, 2.69, (1.80518, 25.42)),
    (-15.9808, 0.13, None),
    (13.8191, 2.27, (1.84666, 23.78)),
    (8.472, 5.0, (1.497, 81.54)),
    (-131.46999, 10.75, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 1.004, None),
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
