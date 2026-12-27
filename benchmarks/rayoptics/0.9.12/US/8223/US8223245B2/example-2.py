"""US8223245B2/example-2: camera lens, 6 elements, 16.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.34 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.522, 2.0, (1.834, 37.2)),  # 1
    (12.967, 4.5, None),
    (17.188, 3.8, (1.788, 41.4)),
    (-115.139, 0.2, None),
    (8.45, 4.01, (1.883, 40.8)),  # 5
    (15.983, 0.8, None),
    (25.492, 1.5, (1.92286, 18.9)),
    (4.907, 1.0, None),  # 8: stop
    (0.0, 0.35, None),
    (21.074, 1.26, (1.92286, 18.9)),  # 10
    (13.212, 2.0, None),
    (11.854, 2.51, (1.883, 40.8)),
    (-20.201, 6.120066, None),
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
