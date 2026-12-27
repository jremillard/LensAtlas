"""US8558939B2/example-7: miniature camera lens, 3 elements, 3.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 3.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1
    (0.0, -0.23, None),  # 2: stop
    (1.031, 0.71, (1.5691, 71.3)),
    (1.981, 0.39, None),
    (-2.569, 0.55, (1.8136, 25.7)),  # 5
    (-2.808, 0.65, None),
    (3.252, 0.56, (1.5831, 59.4)),
    (1.795, 0.2, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.1, None),  # 10
    (0.0, 0.5, (1.4714, 65.2)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.13449, 3.9886e-02, 6.6366e-02, -1.8976e-02, 1.9128e-01, -2.9826e-02, 7.624e-02, 0.0),
    4: (7.4687, 2.7397e-02, 7.8392e-03, 1.9742e-01, -2.8319e-01, -4.919e-01, 5.9938e+00, 0.0),
    5: (-26.102, -3.3539e-01, 2.7367e-01, -2.7429e-01, -3.3272e-01, -1.0195e+00, 3.5232e+00, -2.7483e+00),
    6: (2.3386, -7.469e-02, 1.1859e-01, -4.7898e-02, -1.9613e-02, 1.6142e-02, 9.6339e-02, -7.4998e-02),
    7: (-50.0, -1.6272e-01, 3.7221e-02, -2.6682e-03, 1.786e-03, 2.6062e-04, -1.8932e-04, -7.9133e-06),
    8: (-11.1, -9.3971e-02, 2.3628e-02, -1.1736e-02, 2.2421e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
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
