"""US9753258B2/example-5: miniature camera lens, 6 elements, 6.69 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.69 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.705, None),  # 1: stop
    (3.371, 1.078, (1.544, 55.57)),
    (-75.533, 0.03, None),
    (3.456, 0.32, (1.635, 23.97)),
    (2.196, 0.771, None),  # 5
    (-99.0, 0.569, (1.535, 55.66)),
    (-8.417, 0.04, None),
    (0.0, 0.819, (1.535, 55.66)),
    (0.0, 0.774, None),
    (-8.939, 0.685, (1.544, 55.57)),  # 10
    (-2.547, 0.03, None),
    (-14.314, 1.1, (1.614, 25.58)),
    (97.15, 0.542, None),
    (-95.113, 0.665, (1.535, 55.66)),
    (2.894, 0.34, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.336e-03, -8.379e-04, 2.847e-04, -2.347e-05, 0.0, 0.0, 0.0),
    3: (0.0, 3.922e-03, 6.055e-04, -1.077e-04, -1.347e-05, 0.0, 0.0, 0.0),
    4: (0.0, -4.066e-02, 1.182e-02, -2.344e-03, 1.522e-04, 0.0, 0.0, 0.0),
    5: (0.0, -5.007e-02, 1.22e-02, -2.84e-03, 3.027e-04, -2.78e-05, 0.0, 0.0),
    6: (0.0, 3.85e-03, -2.941e-03, 4.507e-04, -3.684e-05, 0.0, 0.0, 0.0),
    7: (0.0, -6.592e-03, -1.328e-03, 2.404e-04, 4.153e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.903e-02, 2.583e-04, 3.395e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.356e-02, -7.28e-04, -7.937e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.595e-03, 3.611e-03, -1.015e-03, 6.086e-05, 0.0, 0.0, 0.0),
    11: (-2.634, 2.351e-03, 1.843e-03, -5.42e-04, 4.163e-05, 0.0, 0.0, 0.0),
    12: (0.0, 6.077e-03, -4.099e-04, -1.069e-03, 3.083e-04, -3.964e-05, 1.923e-06, 0.0),
    13: (0.0, 5.341e-03, -4.102e-03, 8.805e-04, -1.138e-04, 8.852e-06, -3.821e-07, 7.067e-09),
    14: (0.0, -2.575e-02, 1.012e-03, 3.855e-04, -5.203e-05, 2.681e-06, -5.83e-08, 3.629e-10),
    15: (-7.005, -1.918e-02, 2.539e-03, -2.415e-04, 1.447e-05, -4.7e-07, 6.261e-09, 0.0),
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
