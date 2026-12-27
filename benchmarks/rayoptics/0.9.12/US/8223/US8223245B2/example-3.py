"""US8223245B2/example-3: camera lens, 6 elements, 16.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.655, 2.2, (1.58144, 40.7)),  # 1
    (14.502, 2.5, None),
    (13.909, 4.49, (1.788, 47.4)),
    (-829.954, 0.2, None),
    (9.587, 4.5, (1.883, 40.8)),  # 5
    (21.846, 0.8, None),
    (-1893.4, 1.5, (1.92286, 18.9)),
    (5.819, 0.87, None),  # 8: stop
    (0.0, 0.2, None),
    (7.524, 1.78, (1.92286, 18.9)),  # 10
    (6.524, 2.0, None),
    (10.717, 2.48, (1.883, 40.8)),
    (-21.255, 5.693964, None),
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
