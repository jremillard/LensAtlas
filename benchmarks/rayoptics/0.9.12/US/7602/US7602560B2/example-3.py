"""US7602560B2/example-3: miniature camera lens, 3 elements, 2.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.908, 0.58, (1.58913, 61.2)),  # 1: stop
    (1.364, 0.36, None),
    (6.86, 0.51, (1.583, 30)),
    (1.876, 0.2, None),
    (1.282, 0.81, (1.5318, 56)),  # 5
    (2.407, 0.3, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.196141, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.0317, 3.4889e-01, 5.8841e-01, -4.4796e+00, 1.9493e+01, -2.8479e+01),
    2: (1.2907, 7.8007e-02, 2.1162e+00, -1.5228e+01, 6.9122e+01, -9.62e+01),
    3: (19.624, -3.7559e-01, 9.2259e-01, -2.9172e+00, 3.8301e+00, -1.2864e+00),
    4: (-30.0, -3.0191e-01, 6.5971e-01, -1.017e+00, 7.8018e-01, -2.3788e-01),
    5: (-10.702, -1.9765e-01, 1.2211e-01, -4.8947e-02, -4.2835e-03, 3.7402e-03),
    6: (-21.83, -5.9547e-02, -3.5114e-02, 1.7382e-02, -1.9007e-03, -7.5319e-04),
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
