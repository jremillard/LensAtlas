"""US7324293B2/table-3: camera lens, 8 elements, 20.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.999, 2.43, (1.66672, 48.3)),  # 1: stop
    (83.36, 0.1, None),
    (17.736, 1.2, (1.7725, 49.6)),
    (8.21, 3.3, None),
    (32.129, 1.2, (1.7725, 49.6)),  # 5
    (9.492, 4.2, None),
    (20.295, 4.3, (1.76182, 26.5)),
    (-70.229, 2.55, None),
    (113.064, 5.07, (1.58313, 59.4)),
    (-23.796, 2.0, (1.80518, 25.4)),  # 10
    (28.503, 0.81, None),
    (460.778, 2.72, (1.48749, 70.2)),
    (-12.264, 0.1, None),
    (-84.271, 1.98, (1.6968, 55.5)),
    (-20.25, 37.815847, None),  # 15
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
