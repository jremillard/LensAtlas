"""US9557528B2/example-1: miniature camera lens, 5 elements, 4.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (1.884, 0.51, (1.5447, 56.2)),
    (-45.319, 0.06, None),
    (8.277, 0.23, (1.6347, 23.9)),
    (2.311, 0.41, None),  # 5
    (7.49, 0.56, (1.5447, 56.2)),
    (0.0, 0.48, None),
    (-15.081, 0.48, (1.5447, 56.2)),
    (-2.721, 1.12, None),
    (-2.998, 0.54, (1.5305, 55.7)),  # 10
    (11.833, 0.62, None),
]

ASPHERES = {  # surface: K, A2, A4, ... A14
    1: (0.0, -2.99e+00, 2.22e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.020272, 0.0, 2.1761e-03, 1.9366e-02, -4.1471e-02, 9.8748e-03, 7.1809e-02, -6.5602e-02),
    3: (30.0, 0.0, 3.1067e-02, -2.1519e-02, 7.895e-03, 1.0978e-03, -3.8078e-02, 4.2116e-02),
    4: (-11.802, 0.0, -2.1046e-02, 4.778e-02, -7.2465e-02, 7.1978e-03, 6.5257e-02, -3.5582e-02),
    5: (-10.927, 0.0, 6.7528e-02, 6.2994e-03, -2.4145e-02, 1.668e-02, 8.4368e-03, -6.2737e-03),
    6: (22.585, 0.0, -3.4345e-02, 4.3294e-03, 1.7186e-02, -1.1446e-02, 5.238e-03, -1.0561e-03),
    7: (0.0, 0.0, -4.3789e-02, 6.6696e-03, -4.4142e-03, 2.8354e-03, 1.2391e-03, -1.2019e-04),
    8: (-25.247, 0.0, -2.2966e-02, 1.0703e-02, -6.4318e-03, -1.3726e-04, 6.7066e-04, -1.0982e-04),
    9: (-6.2257, 0.0, -1.9084e-02, 1.978e-02, -3.0251e-03, -2.0296e-04, 5.4352e-05, -3.0457e-06),
    10: (-2.1964, 0.0, -1.784e-02, 4.3295e-03, 3.9813e-07, -3.298e-05, 5.7871e-07, 7.7501e-08),
    11: (3.7078, 0.0, -2.7884e-02, 3.6214e-03, -5.0977e-04, 3.9976e-05, -1.288e-06, 2.1403e-08),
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
            coefs=[*terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
