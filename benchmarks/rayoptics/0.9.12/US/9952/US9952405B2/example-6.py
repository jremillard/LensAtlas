"""US9952405B2/example-6: camera lens, 10 elements, 62.41 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 62.41 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.0807, 4.16, (1.95375, 32.32)),  # 1
    (64.9141, 0.13, None),
    (20.9422, 5.21, (1.48749, 70.24)),
    (109.2184, 0.05, None),
    (91.5454, 1.59, (1.69895, 30.13)),  # 5
    (15.4158, 7.378, None),
    (0.0, 11.7, None),  # 7: stop
    (-18.8939, 2.39, (1.59282, 68.62)),
    (-15.9781, 1.05, (1.5927, 35.31)),
    (-37.0896, 0.68, None),  # 10
    (-58.4714, 4.13, (1.788, 47.37)),
    (-32.2205, 0.09, None),
    (-152.8444, 4.2, (1.816, 46.62)),
    (-38.271, 1.29, None),
    (97.9518, 6.94, (1.6968, 55.53)),  # 15
    (-52.325, 1.49, (1.60342, 38.03)),
    (133.4858, 4.87, None),
    (-120.0034, 1.48, (1.755, 52.32)),
    (3200.1859, 27.7298, None),
    (0.0, 3.0, (1.5168, 64.2)),  # 20
    (0.0, 0.5692, None),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
