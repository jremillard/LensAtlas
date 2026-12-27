"""US8988793B2/example-3: miniature camera lens, 5 elements, 5.905 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.905 / 3.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.715, 0.82, (1.5346, 56)),  # 1: stop
    (-9.433, 0.058, None),
    (8.995, 0.448, (1.6142, 26)),
    (1.512, 0.345, None),
    (4.101, 0.77, (1.5346, 56)),  # 5
    (5.06, 0.557, None),
    (-5.909, 0.453, (1.6142, 26)),
    (-6.261, 0.171, None),
    (2.133, 0.696, (1.5346, 56)),
    (1.822, 0.235, None),  # 10
    (0.0, 0.3, (1.5163, 64.12)),
    (0.0, 1.248, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.748e-03, -6.028e-03, 3.41e-02, -2.208e-02, 0.0, 0.0, 0.0),
    2: (0.0, 9.597e-02, 1.868e-01, -4.09e-01, 2.008e-01, 0.0, 0.0, 0.0),
    3: (0.0, 1.786e-02, 3.03e-01, -5.887e-01, 2.732e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.254e-01, 3.624e-01, -4.699e-01, 2.04e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.074e-01, 1.674e-01, -8.02e-02, 1.429e-02, 0.0, 0.0, 0.0),
    6: (0.0, -9.229e-02, 1.3e-01, -2.237e-01, 2.431e-01, -1.248e-01, 2.626e-02, -2.083e-04),
    7: (0.0, 1.722e-01, -2.438e-01, 1.486e-01, -5.376e-02, -8.934e-03, 1.232e-02, -1.89e-03),
    8: (0.0, -1.534e-02, 3.45e-02, -4.167e-02, 1.454e-02, -3.636e-03, 1.329e-03, -2.025e-04),
    9: (-15.41, -3.113e-01, 1.666e-01, -4.358e-02, 1.88e-03, 8.446e-04, 1.385e-04, -4.609e-05),
    10: (-13.53, -1.766e-01, 8.321e-02, -3.23e-02, 9.143e-03, -1.783e-03, 2.034e-04, -1.12e-05),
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
