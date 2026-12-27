"""US9519121B2/example-3: miniature camera lens, 5 elements, 1.175 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.175 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.62697, 0.79999, (1.7725, 49.6)),  # 1
    (2.6, 1.3413, None),
    (-8.77389, 0.59999, (1.53391, 55.89)),
    (0.85236, 0.50001, None),
    (1.52619, 1.34321, (1.61399, 25.53)),  # 5
    (10989.01099, 0.10244, None),
    (0.0, 0.14946, None),  # 7: stop
    (2.28988, 0.40001, (1.61399, 25.53)),
    (0.75, 1.79999, (1.53391, 55.89)),
    (-1.39575, 2.00001, None),  # 10
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.0116, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8
    3: (-1.0, -2.731503e-02, -8.3576366e-03, 9.5427273e-03, 4.0010476e-03, -2.2043143e-03),
    4: (-1.0, -2.0941035e-01, 1.4273573e-01, -1.6601097e-01, 1.4827457e-02, 6.4026323e-02),
    5: (-1.0, -6.7484716e-02, 6.5256916e-02, 2.9340677e-02, -2.2534782e-01, 1.5425375e-01),
    6: (-1.0, 1.3866239e-01, -9.186402e-01, 2.3639788e+00, -2.8965973e+00, 1.4176429e+00),
    8: (-1.0, -2.4548887e-01, 9.2042464e-01, -2.0221613e+00, 2.1377845e+00, -8.6931212e-01),
    9: (-2.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 3.026248e-02, -3.7012788e-02, 2.9593298e-02, 1.0837913e-02, -1.1598089e-02),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
