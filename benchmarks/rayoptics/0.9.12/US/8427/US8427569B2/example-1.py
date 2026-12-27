"""US8427569B2/example-1: miniature camera lens, 5 elements, 5.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.868, 0.99, (1.5447, 56.2)),  # 1
    (-12.867, 0.03, None),
    (0.0, 0.07, None),  # 3: stop
    (-77.808, 0.3, (1.632, 23.4)),
    (3.13, 0.52, None),  # 5
    (-7.802, 0.49, (1.632, 23.4)),
    (-5.364, 0.45, None),
    (-3.734, 0.89, (1.5447, 56.2)),
    (-1.726, 0.67, None),
    (-3.739, 0.5, (1.5447, 56.2)),  # 10
    (3.354, 0.6, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.350956, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.086114, -3.6919e-03, -1.143e-03, -2.9234e-03, 6.6419e-04, 3.5265e-04, -7.1249e-04),
    2: (-30.0, 4.4743e-03, 5.9395e-03, -2.09e-03, -8.7392e-03, -4.9763e-03, 6.9078e-03),
    4: (-30.0, 8.271e-03, 4.1884e-02, -2.6557e-02, -6.8997e-03, 9.5617e-03, 7.3542e-05),
    5: (-2.3003, 2.2682e-02, 5.437e-02, -3.2869e-02, 2.4226e-02, -1.222e-03, 2.9419e-04),
    6: (8.2463, -4.3229e-02, -4.0332e-03, 1.5689e-02, -3.7481e-03, -8.8751e-03, 7.6279e-03),
    7: (2.9935, -2.2578e-02, 3.041e-03, 2.1938e-03, -2.6762e-04, -1.4594e-04, 1.059e-04),
    8: (0.30708, -8.5437e-03, 2.6674e-03, -6.8745e-04, 4.3849e-05, 8.9749e-05, 2.8962e-07),
    9: (-3.572, -3.5914e-02, 1.033e-02, -2.0492e-03, 3.6205e-04, -3.2677e-06, -7.4676e-07),
    10: (-2.0269, -3.5375e-02, 9.3988e-03, -4.0696e-04, -1.4538e-04, 2.6796e-05, -1.4283e-06),
    11: (-21.437, -2.9215e-02, 4.9291e-03, -6.8365e-04, 6.2355e-05, -4.4044e-06, 1.8806e-07),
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
