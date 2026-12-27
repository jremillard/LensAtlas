"""US9753258B2/example-3: miniature camera lens, 6 elements, 6.91 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.91 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.419, None),  # 1: stop
    (3.571, 0.734, (1.544, 55.57)),
    (-37.353, 0.154, None),
    (4.285, 0.402, (1.635, 23.97)),
    (2.452, 0.732, None),  # 5
    (15.056, 1.498, (1.535, 55.66)),
    (-14.022, 0.773, None),
    (-5.726, 0.857, (1.535, 55.66)),
    (-2.04, 0.03, None),
    (-20.353, 0.712, (1.614, 25.58)),  # 10
    (32.334, 0.334, None),
    (20.588, 0.677, (1.535, 55.66)),
    (2.287, 0.358, None),
    (0.0, 0.567, (1.535, 55.66)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.575, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.958e-03, -5.816e-04, 3.708e-04, -1.587e-05, 0.0, 0.0, 0.0),
    3: (0.0, 3.7e-03, 1.596e-03, -3.538e-04, 3.517e-06, 0.0, 0.0, 0.0),
    4: (0.0, -3.5e-02, 1.217e-02, -2.793e-03, 1.444e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.636e-02, 1.314e-02, -2.995e-03, 1.896e-04, 6.141e-06, 0.0, 0.0),
    6: (0.0, -5.817e-03, -1.309e-03, 5.144e-04, -9.507e-05, 0.0, 0.0, 0.0),
    7: (0.0, -5.864e-03, -2.003e-03, 3.694e-05, -1.094e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.111e-03, 2.132e-03, -9.943e-04, 6.648e-05, 0.0, 0.0, 0.0),
    9: (-3.083, -7.152e-04, 1.46e-03, -5.202e-04, 4.827e-05, 0.0, 0.0, 0.0),
    10: (0.0, 3.348e-03, -8.732e-04, -1.029e-03, 3.057e-04, -4.08e-05, 2.04e-06, 0.0),
    11: (0.0, 2.307e-03, -4.339e-03, 8.988e-04, -1.13e-04, 8.784e-06, -3.87e-07, 7.464e-09),
    12: (0.0, -2.815e-02, 1.007e-03, 3.88e-04, -5.22e-05, 2.693e-06, -5.591e-08, 2.296e-10),
    13: (-6.691, -2.114e-02, 2.424e-03, -2.287e-04, 1.45e-05, -4.743e-07, 6.089e-09, 0.0),
    14: (0.0, -1.536e-03, 3.785e-05, 1.059e-07, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 1.06e-03, -4.052e-05, -1.726e-06, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
