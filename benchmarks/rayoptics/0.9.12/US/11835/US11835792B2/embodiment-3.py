"""US11835792B2/embodiment-3: miniature camera lens, 5 elements, 3.78 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.78 / 2.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.344, 0.61, (1.5444, 55.82)),  # 1: stop
    (8.979, 0.078, None),
    (265.187, 0.2, (1.67, 19.39)),
    (5.175, 0.278, None),
    (-4.943, 0.353, (1.6501, 21.44)),  # 5
    (-4.769, 0.577, None),
    (2.952, 0.41, (1.64, 23.54)),
    (1.836, 0.24, None),
    (1.646, 0.679, (1.5444, 55.82)),
    (1.545, 0.25, None),  # 10
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.546, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.28272, -4.4668e-03, 1.0369e-01, -8.0787e-01, 3.5627e+00, -1.0561e+01, 2.0011e+01, -2.3562e+01, 1.5549e+01, -4.3879e+00),
    2: (-40.297, -1.1662e-01, 1.1331e-01, -2.2734e-01, 9.0441e-01, -3.3921e+00, 7.2635e+00, -8.3589e+00, 4.4805e+00, -7.1932e-01),
    3: (-99.5, -5.8624e-02, 2.8195e-01, 5.7555e-01, -5.2427e+00, 2.0652e+01, -4.9575e+01, 7.4383e+01, -6.3403e+01, 2.3223e+01),
    4: (-64.593, 6.5333e-02, 5.0889e-01, -3.2858e+00, 2.2855e+01, -1.0337e+02, 2.9389e+02, -5.0532e+02, 4.827e+02, -1.9663e+02),
    5: (-15.717, -2.3136e-01, -9.7063e-02, 1.7822e+00, -1.3457e+01, 5.678e+01, -1.4337e+02, 2.1497e+02, -1.7459e+02, 5.8726e+01),
    6: (-14.436, -2.0574e-01, 1.6269e-01, -6.2519e-01, 2.7542e+00, -8.3322e+00, 1.6481e+01, -1.9704e+01, 1.3055e+01, -3.673e+00),
    7: (-44.841, -2.1966e-02, -3.4358e-02, -1.2859e-02, -6.6889e-02, 1.5175e-01, -1.4219e-01, 7.0368e-02, -1.7429e-02, 1.6805e-03),
    8: (-23.683, -1.1673e-01, 2.0535e-01, -2.9362e-01, 2.4187e-01, -1.2763e-01, 4.4083e-02, -9.5724e-03, 1.1792e-03, -6.2705e-05),
    9: (-11.85, -3.1783e-01, 2.1409e-01, -9.2895e-02, 3.054e-02, -7.3068e-03, 1.1835e-03, -1.202e-04, 6.8037e-06, -1.621e-07),
    10: (-2.7676, -2.6235e-01, 1.8915e-01, -1.0818e-01, 4.3249e-02, -1.1332e-02, 1.8738e-03, -1.8616e-04, 1.0059e-05, -2.2567e-07),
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
