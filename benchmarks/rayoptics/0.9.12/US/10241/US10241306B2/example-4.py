"""US10241306B2/example-4: telephoto lens, 19 elements, 489.999 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 489.999 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (199.588, 13.5, (1.48749, 70.23)),  # 1
    (1212.097, 35.0, None),
    (95.779, 16.6, (1.43875, 94.66)),
    (343.469, 21.004, None),
    (168.922, 3.5, (1.7725, 49.6)),  # 5
    (63.825, 16.5, (1.43875, 94.66)),
    (388.34, 2.155, None),
    (116.181, 13.0, (1.43875, 94.66)),
    (-305.996, 3.0, (1.6935, 53.21)),
    (199.464, 66.671, None),  # 10
    (165.749, 8.0, (1.6727, 32.1)),
    (-104.011, 4.0, (1.91082, 35.25)),
    (-6747.942, 5.65, None),
    (0.0, 16.65, None),  # 14: stop
    (391.8, 2.2, (1.8081, 22.76)),  # 15
    (-88.303, 0.9, (1.7725, 49.6)),
    (37.564, 25.39, None),
    (34.19, 1.0, (1.92286, 20.88)),
    (26.923, 5.0, (1.48749, 70.23)),
    (-161.657, 3.6, None),  # 20
    (122.039, 3.1, (1.8081, 22.76)),
    (-52.683, 0.9, (1.6968, 55.53)),
    (22.975, 4.632, None),
    (-38.276, 0.9, (1.741, 52.64)),
    (196.791, 3.892, None),  # 25
    (48.16, 7.801, (1.56732, 42.82)),
    (-22.764, 2.5, (1.92286, 20.88)),
    (-35.997, 10.3, None),
    (46.777, 5.9, (1.738, 32.26)),
    (-91.048, 2.3, (1.92286, 20.88)),  # 30
    (167.052, 32.942013, None),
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
