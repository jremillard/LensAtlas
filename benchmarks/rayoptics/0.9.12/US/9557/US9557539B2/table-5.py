"""US9557539B2/table-5: camera lens, 10 elements, 20 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 20 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (63.562, 1.0, (1.48749, 70.2)),  # 1
    (11.981, 4.593, None),
    (18.014, 3.274, (1.72916, 54.7)),
    (-34.66, 0.1, None),
    (14.376, 1.995, (1.816, 46.6)),  # 5
    (21.603, 1.765, None),
    (-48.22, 1.0, (1.6134, 44.3)),
    (9.158, 1.361, None),
    (0.0, 1.4, None),  # 9: stop
    (-8.58, 1.0, (1.6134, 44.3)),  # 10
    (21.064, 2.832, (1.497, 81.6)),
    (-13.049, 0.1, None),
    (85.505, 3.224, (1.497, 81.6)),
    (-13.99, 0.1, None),
    (42.887, 2.31, (1.43875, 95)),  # 15
    (-20.872, 4.0, None),
    (48.657, 1.0, (1.65412, 39.7)),
    (16.978, 0.854, None),
    (22.498, 1.886, (1.7432, 49.3)),
    (177.055, 14.13, None),  # 20
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 0.996216, None),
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
