"""US8223245B2/example-5: camera lens, 6 elements, 16.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.103, 2.0, (1.80518, 25.4)),  # 1
    (10.512, 0.92, None),
    (11.906, 4.09, (1.883, 40.3)),
    (2744.38, 0.2, None),
    (7.726, 2.74, (1.883, 40.8)),  # 5
    (12.582, 0.8, None),
    (18.419, 0.8, (1.92286, 18.9)),
    (5.599, 1.0, None),
    (0.0, 1.35, None),  # 9: stop
    (38.529, 0.75, (1.51742, 52.4)),  # 10
    (6.605, 1.0, None),
    (9.144, 2.96, (1.816, 46.6)),
    (-18.269, 5.888361, None),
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
