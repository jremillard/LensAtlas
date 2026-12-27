"""US8704936B2/example-5: miniature camera lens, 4 elements, 3.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.59 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.463, 0.55, (1.53463, 56.22)),
    (-6.884, 0.05, None),
    (-2262.705, 0.28, (1.61417, 25.64)),
    (2.229, 0.55, None),  # 5
    (-2.627, 0.52, (1.53463, 56.22)),
    (-1.169, 0.43, None),
    (-2788.366, 0.67, (1.53463, 56.22)),
    (1.718, 0.37, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.235, -2.76954e-02, 1.48336e-01, -5.3393e-01, 7.81816e-01, -4.25614e-01, 5.17623e-02, -3.49565e-01),
    3: (-9.579, 2.64908e-01, -9.49443e-01, 7.14918e-01, 1.03706e+00, -9.87431e-01, -6.00998e-01, -8.78512e-01),
    4: (9646668.461, 3.52285e-01, -1.04991e+00, 3.29078e-01, 2.25296e+00, 7.51096e-02, -6.64613e+00, 4.10061e+00),
    5: (-0.851, 1.52746e-01, -8.10654e-02, -5.13915e-01, 1.14627e+00, 5.6209e-01, -2.93801e+00, 1.7828e+00),
    6: (-3.072, -6.1352e-02, 3.585e-02, -9.90242e-02, 1.14086e-01, -4.04065e-02, 0.0, 0.0),
    7: (-4.464, -2.15279e-01, 2.18995e-01, -2.57562e-01, 1.92028e-01, -4.53413e-02, 0.0, 0.0),
    8: (-873468281904.0, -7.77002e-02, -5.8536e-03, 2.09113e-02, -6.87374e-03, 9.50254e-04, -5.06446e-05, 0.0),
    9: (-6.438, -7.7722e-02, 2.52121e-02, -6.95746e-03, 1.11835e-03, -9.67326e-05, 4.21754e-06, 0.0),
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
