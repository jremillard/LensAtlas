"""US9036275B2/example-9: miniature camera lens, 5 elements, 3.71 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.71 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (1.417, 0.61, (1.5447, 56.2)),
    (-35.43, 0.05, None),
    (-28.722, 0.27, (1.6347, 23.9)),
    (3.392, 0.38, None),  # 5
    (3.767, 0.32, (1.6347, 23.9)),
    (3.517, 0.39, None),
    (-10.152, 0.69, (1.5447, 56.2)),
    (-1.053, 0.24, None),
    (-1.549, 0.45, (1.5305, 55.7)),  # 10
    (2.28, 0.26, None),
    (0.0, 0.25, (1.5163, 64.1)),
    (0.0, 0.397257, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.24817, -7.4772e-03, -1.3529e-02, -5.7476e-02, 2.3789e-02, 1.4248e-02, -1.3426e-01),
    3: (30.0, -3.1234e-02, -9.1389e-02, 4.5309e-02, -6.3182e-02, -6.8757e-02, 6.2023e-02),
    4: (-30.0, 4.0655e-02, 7.1909e-02, -1.2072e-01, 5.0445e-02, 1.0934e-01, -4.0829e-02),
    5: (-8.1961, 9.7525e-02, 1.0268e-01, -2.5257e-03, -2.0555e-02, 1.7001e-02, 1.2224e-01),
    6: (-5.6859, -1.8443e-01, 2.6593e-02, -5.4674e-04, -3.4613e-02, 7.1971e-02, -7.177e-02),
    7: (-29.555, -7.4031e-02, -4.1076e-02, 1.4762e-02, 1.6503e-02, 1.5105e-03, -3.8687e-03),
    8: (28.962, -1.8975e-02, 3.6966e-02, -3.8773e-02, -2.5399e-03, 1.112e-02, -2.3734e-03),
    9: (-2.7231, 1.4649e-03, 5.6088e-02, -2.2148e-02, -9.3069e-04, 1.4327e-03, -1.2286e-04),
    10: (-5.5672, -5.4516e-02, 1.8814e-02, 3.6267e-04, -4.2331e-04, -7.0943e-06, 5.3946e-06),
    11: (-13.816, -6.4542e-02, 1.862e-02, -4.396e-03, 3.9423e-04, -1.2358e-05, 1.4789e-06),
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
