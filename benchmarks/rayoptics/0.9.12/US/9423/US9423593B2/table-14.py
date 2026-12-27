"""US9423593B2/table-14: miniature camera lens, 5 elements, 4.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.789, 0.27, (1.635, 24)),  # 1
    (1.136, 0.06, None),
    (1.211, 0.63, (1.544, 56.1)),
    (-22.704, 0.0, None),
    (0.0, 0.05, None),  # 5: stop
    (2.689, 0.27, (1.635, 24)),
    (1.943, 0.95, None),
    (-4.789, 0.61, (1.544, 56.1)),
    (-1.177, 0.28, None),
    (-3.256, 0.4, (1.544, 56.1)),  # 10
    (1.91487, 0.23, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.72, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.66521, -5.1284e-02, 6.87451e-02, -6.829e-02, 5.35837e-02, -1.6149e-02),
    2: (-3.467763, -3.407e-02, 3.51119e-02, -3.7097e-02, 6.72905e-02, 0.0),
    3: (-2.55948, 1.53702e-02, 3.78575e-02, -7.812e-02, 4.93466e-02, 0.0),
    4: (0.0, 4.61923e-02, -1.62695e-01, 4.9779e-02, 5.19543e-02, -3.4547e-02),
    6: (0.0, -1.622e-02, -1.15379e-01, 1.5885e-03, 2.336525e-01, -1.19732e-01),
    7: (-8.51905, 9.76116e-02, -1.13339e-01, 1.202049e-01, -6.2109e-02, 9.68946e-02),
    8: (16.6167, -5.763e-02, 3.0638e-02, -1.4917e-01, 1.55924e-01, -8.249e-02),
    9: (-0.54706, 1.66092e-01, -1.3398e-01, 9.8135e-02, -4.502e-02, 9.864e-03),
    10: (0.0, -5.256e-02, 4.4848e-02, -9.29e-03, 5.87e-04, 0.0),
    11: (-15.2671, -7.943e-02, 3.3454e-02, -1.084e-02, 1.88e-03, -1.32e-04),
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
