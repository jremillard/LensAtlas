"""US11892708B2/example-2: wide-angle lens, 10 elements, 5.13 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.13 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.835, 1.9, (1.8515, 40.8)),  # 1
    (11.044, 5.89, None),
    (16.936, 1.05, (2.001, 29.1)),
    (10.396, 7.26, None),
    (-14.348, 0.85, (1.8515, 40.8)),  # 5
    (78.512, 1.83, None),
    (-171.522, 3.9, (1.9165, 31.6)),
    (-16.12, 6.99, None),
    (0.0, 13.4, (1.51633, 64.1)),
    (0.0, 2.05, None),  # 10
    (0.0, 1.65, None),  # 11: stop
    (32.437, 0.5, (1.90043, 37.4)),
    (11.736, 3.0, (1.54072, 47.2)),
    (-19.189, 0.15, None),
    (0.0, 13.4, (1.51633, 64.1)),  # 15
    (0.0, 2.17, None),
    (40.449, 2.0, (1.80809, 22.8)),
    (-112.028, 0.15, None),
    (19.706, 4.25, (1.497, 81.6)),
    (-26.991, 0.32, None),  # 20
    (-125.299, 0.75, (2.00069, 25.5)),
    (9.886, 6.9, (1.497, 81.6)),
    (-22.112, 13.21, None),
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
