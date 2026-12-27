"""US8111471B2/table-1: miniature camera lens, 5 elements, 2.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.861, 0.25, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.514, 58.1)),
    (1.821, 0.493, None),
    (-1.314, 0.465, (1.5264, 53.8)),  # 5
    (-1.344, 0.406, None),
    (1.542, 0.083, (1.514, 58.1)),
    (0.0, 0.3, (1.474, 56.4)),
    (0.0, 0.127, (1.514, 58.1)),
    (0.955, 0.265, None),  # 10
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.168938, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.4487, -3.1844e-02, -6.3134e-03, -3.6913e-01, 6.1429e-01, 0.0, 0.0),
    4: (8.8269, 9.1256e-02, 2.5991e-01, -1.5519e+00, 9.6274e+00, 0.0, 0.0),
    5: (1.1098, -4.8314e-01, -3.6282e-01, -4.5625e-02, 2.5632e+00, -3.6783e+01, 9.6597e+01),
    6: (1.3715, -5.0337e-01, 8.2425e-01, -9.1265e-01, 1.589e-01, 9.8458e-01, 6.2717e-01),
    7: (-12.236, -5.4692e-01, 3.3789e-01, -6.7237e-03, -5.0642e-02, 1.197e-02, 0.0),
    10: (-5.7937, -1.9051e-01, 8.5532e-02, -4.5603e-02, 1.6487e-02, -2.3766e-03, 0.0),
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
