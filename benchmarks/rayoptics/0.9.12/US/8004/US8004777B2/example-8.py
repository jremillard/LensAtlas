"""US8004777B2/example-8: miniature camera lens, 4 elements, 2.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.618, 0.581, (1.5305, 55.7)),
    (-1.297, 0.05, None),
    (148.369, 0.35, (1.632, 23.4)),
    (2.034, 0.351, None),  # 5
    (-1.327, 0.489, (1.5305, 55.7)),
    (-0.895, 0.39, None),
    (1.54, 0.4, (1.5305, 55.7)),
    (0.803, 0.6, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.389581, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-17.1126, -1.61449e-01, -2.75515e-02, -1.17995e+00, 9.40235e-01, 0.0),
    3: (-0.81581, -1.33769e-01, -2.49984e-02, -1.41487e-02, -5.83369e-01, 0.0),
    4: (-30.0, -1.52548e-01, 1.661e-01, -2.69768e-02, -5.12867e-02, 0.0),
    5: (-3.09446, -8.14151e-02, -3.91576e-02, 9.42249e-02, -1.55909e-01, 0.0),
    6: (-1.26418, 1.67816e-01, 1.39863e-01, 1.45164e-01, -2.99909e-01, 0.0),
    7: (-2.15444, -5.75078e-02, 1.20401e-01, 2.13831e-01, 5.70788e-02, -1.35362e-01),
    8: (-12.066, -1.7249e-01, 8.57251e-02, -2.76648e-02, 6.00163e-03, -5.73111e-04),
    9: (-4.69239, -1.24754e-01, 5.10163e-02, -1.44935e-02, 2.05777e-03, -1.35338e-04),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
