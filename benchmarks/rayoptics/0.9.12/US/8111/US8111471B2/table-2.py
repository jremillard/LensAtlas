"""US8111471B2/table-2: miniature camera lens, 5 elements, 2.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.894, 0.211, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.514, 58.1)),
    (2.024, 0.44, None),
    (-1.321, 0.551, (1.5264, 53.8)),  # 5
    (-1.437, 0.262, None),
    (1.011, 0.193, (1.514, 58.1)),
    (0.0, 0.3, (1.474, 56.4)),
    (0.0, 0.052, (1.514, 58.1)),
    (0.807, 0.365, None),  # 10
    (0.0, 0.2, (1.5163, 64.1)),
    (0.0, 0.198144, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.45017, -3.0147e-02, -4.1257e-01, 2.0135e+00, -3.0301e+00, 0.0, 0.0),
    4: (7.5842, 1.6963e-02, 8.3981e-01, 2.2278e-01, 8.0664e+00, 0.0, 0.0),
    5: (0.87857, -3.0782e-01, -9.4141e-01, 8.1061e+00, 3.7374e+00, -3.3952e+01, 9.5374e+01),
    6: (1.6116, -7.14e-01, 1.197e+00, -1.1439e+00, -2.4877e-01, 8.9988e-01, 1.0351e+00),
    7: (-6.2062, -5.5124e-01, 3.3117e-01, -4.6084e-03, -5.0008e-02, 1.1666e-02, 0.0),
    10: (-4.0471, -2.1565e-01, 1.1138e-01, -5.3388e-02, 1.6442e-02, -2.1473e-03, 0.0),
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
