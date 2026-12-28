"""US8587877B2/table-9: wide-angle lens, 9 elements, 7.592 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.592 / 3.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.082, 2.0, (1.60311, 60.7)),  # 1
    (16.284, 7.932, None),
    (100.849, 2.0, (1.6968, 55.5)),
    (10.253, 9.105, None),
    (18.23, 3.5, (1.71736, 29.5)),  # 5
    (-32.781, 0.5, None),
    (-46.143, 1.0, (1.8061, 40.7)),
    (8.795, 1.0, None),
    (12.807, 3.4, (1.71736, 29.5)),
    (311.93, 3.715, None),  # 10
    (0.0, 2.454, None),  # 11: stop
    (-58.765, 3.4, (1.7725, 49.6)),
    (-12.403, 0.2, None),
    (0.0, 4.0, (1.58913, 61.3)),
    (-8.78, 2.3, (1.84666, 23.8)),  # 15
    (-31.509, 6.246, None),
    (0.0, 2.952, (1.618, 63.4)),
    (-24.646, 17.510061, None),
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
