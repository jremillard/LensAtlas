"""US8411374B2/example-4: miniature camera lens, 5 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.838, 0.74, (1.53368, 55.9)),
    (-5.678, 0.05, None),
    (12.0, 0.34, (1.6142, 25.59)),
    (1.663, 0.38, None),  # 5
    (6.878, 0.5, (1.53368, 55.9)),
    (-46.847, 0.46, None),
    (-2.348, 0.57, (1.53368, 55.9)),
    (-1.027, 0.48, None),
    (-5.836, 0.35, (1.53368, 55.9)),  # 10
    (1.964, 0.46, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.5, 2.21594e-02, -1.13509e-02, 1.48134e-02, 0.0, 0.0),
    3: (-150.399, 4.20523e-03, 5.46571e-02, -2.96955e-02, 0.0, 0.0),
    4: (-396.79, -3.21244e-02, 9.03092e-02, -5.34768e-02, -7.91713e-03, 0.0),
    5: (0.792, -1.88389e-01, 1.6814e-01, -9.11864e-02, 3.25383e-03, 0.0),
    6: (-92.351, -3.86816e-02, -3.58225e-02, 2.47229e-02, 7.34111e-03, 0.0),
    7: (-428.024, -5.04841e-02, 3.44267e-02, -6.34054e-02, 2.7561e-02, 0.0),
    8: (1.65, -3.50311e-02, 1.31496e-01, -7.22487e-02, 1.72453e-02, 3.93877e-04),
    9: (-1.13, 7.91528e-02, -2.63691e-02, 2.30917e-02, -2.36473e-03, -1.02213e-03),
    10: (0.435, 2.45806e-02, -2.52262e-02, 4.7992e-03, 1.5911e-04, -7.18346e-05),
    11: (-11.491, -3.64367e-02, 4.92305e-03, -1.90292e-03, 3.02521e-04, -1.90752e-05),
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
