"""US9261673B2/example-3: miniature camera lens, 7 elements, 9.16 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.16 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.686, 1.56, (1.5346, 56.1)),  # 1
    (44.083, -0.003, None),
    (0.0, 0.105, None),  # 3: stop
    (9.892, 0.859, (1.6355, 24)),
    (5.248, 0.157, None),  # 5
    (9.581, 0.717, (1.5346, 56.1)),
    (-35.654, 0.786, None),
    (-4.605, 0.788, (1.5346, 56.1)),
    (-4.271, 0.03, None),
    (-12.412, 1.699, (1.6355, 24)),  # 10
    (-10.957, 0.942, None),
    (9.961, 0.965, (1.6355, 24)),
    (5.142, 0.623, None),
    (5.891, 1.292, (1.5346, 56.1)),
    (3.732, 0.7, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.228e-04, 5.257e-05, -7.167e-05, 6.642e-06, -2.064e-07, -1.718e-08, -3.672e-09),
    2: (0.0, 1.706e-02, -1.665e-02, 5.716e-03, -9.533e-04, 4.016e-05, 9.227e-06, -1.01e-06),
    4: (0.0, 1.824e-02, -2.073e-02, 7.501e-03, -1.362e-03, 8.09e-05, 1.019e-05, -1.349e-06),
    5: (0.0, 1.418e-02, -1.191e-02, 2.763e-03, -3.305e-04, 9.678e-06, 1.516e-06, -3.088e-08),
    6: (0.0, 1.439e-02, -7.365e-03, 1.463e-03, -1.649e-04, 9.715e-06, 3.826e-07, -5.052e-08),
    7: (0.0, -4.115e-03, -4.089e-04, 2.326e-04, -1.364e-05, -4.022e-07, -3.544e-07, 2.426e-10),
    8: (0.0, -8.156e-03, 7.335e-04, 1.82e-04, -3.874e-05, 9.548e-08, 2.413e-07, 3.202e-08),
    9: (0.0, -3.284e-03, 1.711e-04, -3.665e-05, -1.211e-06, -1.67e-06, 1.315e-07, 3.488e-08),
    10: (0.0, -3.774e-03, -1.071e-03, -1.09e-04, -1.136e-06, -1.366e-06, -6.579e-08, -7.522e-09),
    11: (0.0, -1.977e-03, -3.375e-04, 5.84e-06, -9.285e-07, 9.105e-08, 7.992e-09, 1.009e-11),
    12: (0.0, -5.918e-03, -1.97e-05, 2.285e-06, 2.484e-07, 6.113e-09, 6.331e-10, -6.092e-11),
    13: (0.0, -7.396e-03, 8.056e-05, 2.029e-06, -9.873e-08, 3.717e-09, -5.325e-11, -5.178e-12),
    14: (0.0, -1.274e-02, 4.084e-04, -7.883e-07, 4.755e-08, -4.159e-09, -4.673e-10, 1.49e-11),
    15: (-4.383, -5.567e-03, 2.4e-04, -9.162e-06, 1.827e-07, 9.388e-09, -5.768e-10, 8.323e-12),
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
