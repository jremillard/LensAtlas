"""US11086101B2/example-2: wide-angle lens, 11 elements, 6.235 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 6.235 / 1.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.00601, 2.099, (1.7725, 49.6)),  # 1
    (10.57761, 2.931, None),
    (19.51459, 1.647, (1.85025, 30.05)),
    (10.38297, 2.999, None),
    (114.17207, 1.94, (1.804, 46.58)),  # 5
    (14.94225, 5.151, None),
    (20.80895, 4.798, (1.72916, 54.68)),
    (-20.80895, 2.0, None),
    (27.54248, 1.153, (1.8515, 40.78)),
    (8.26018, 3.118, None),  # 10
    (21.41521, 2.012, (1.84666, 23.78)),
    (327.02495, 3.1, None),
    (0.0, 7.271, None),  # 13: stop
    (69.62238, 3.459, (1.72, 43.69)),
    (-16.39164, 0.297, None),  # 15
    (23.65244, 0.9, (1.58144, 40.75)),
    (11.48962, 0.527, None),
    (16.91028, 5.445, (1.618, 63.33)),
    (-9.84137, 0.9, (1.89286, 20.36)),
    (-61.61543, 0.55, None),  # 20
    (1061.10716, 2.3, (1.72916, 54.68)),
    (-31.93063, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.361, None),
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
