"""US9477081B2/example-5: wide-angle lens, 12 elements, 2.32 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 2.32 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.3684, 0.9, (1.76802, 49.24)),  # 1
    (9.8845, 5.562, None),
    (14.54922, 2.102, (1.85026, 32.27)),
    (4.76284, 3.263, None),
    (-14.40439, 0.919, (1.43875, 94.93)),  # 5
    (7.17813, 1.203, None),
    (370.36612, 0.81, (1.43875, 94.93)),
    (6.21441, 3.8, (1.57501, 41.5)),
    (-16.16775, 0.2, None),
    (11.89219, 5.409, (1.84666, 23.78)),  # 10
    (4.67295, 3.221, (1.6398, 34.46)),
    (-40.07584, 1.0, None),
    (0.0, 0.946, None),  # 13: stop
    (16.72395, 2.108, (1.603, 65.44)),
    (-23.88344, 1.025, None),  # 15
    (42.02299, 1.001, (1.883, 40.76)),
    (5.78192, 2.684, (1.43875, 94.93)),
    (-8.62362, 0.2, None),
    (8.28735, 3.366, (1.43875, 94.93)),
    (-6.28601, 0.98, (1.84666, 23.78)),  # 20
    (-8.42547, 1.0, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 4.001, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (0.0, 1.499661e-03, -2.7219255e-04, 1.8434531e-05, -2.8435061e-07, -1.0643544e-09, -7.1264967e-10, 1.5341078e-11, 3.8327523e-12, -6.5462697e-13, -5.2170476e-15, 3.5259154e-15),
    2: (0.0, 1.4055821e-03, -1.99278e-04, 3.8616484e-06, 4.9469469e-07, -1.8386387e-09, 2.7777953e-10, 1.0095603e-10, 5.1860189e-12, 8.5093318e-13, -1.5275724e-14, -1.650598e-14),
    14: (0.0, 2.0982745e-04, 0.0, -7.7241588e-06, 0.0, 3.2533896e-07, 0.0, -2.9576025e-08, 0.0, -1.0590043e-10, 0.0, 0.0),
    15: (0.0, 3.0652946e-04, 0.0, -1.9379868e-05, 0.0, 8.2026333e-07, 0.0, -1.9027027e-08, 0.0, -5.1944177e-11, 0.0, 0.0),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
