"""US7602560B2/example-4: miniature camera lens, 3 elements, 2.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.881, 0.59, (1.5318, 56)),  # 1: stop
    (1.492, 0.36, None),
    (7.302, 0.5, (1.583, 30)),
    (1.68, 0.2, None),
    (1.189, 0.81, (1.5318, 56)),  # 5
    (2.207, 0.3, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.195994, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.8179, 3.3484e-01, 6.4428e-01, -4.3931e+00, 1.9161e+01, -2.8148e+01),
    2: (1.0945, 1.5009e-01, 1.1935e+00, -6.9791e+00, 3.7606e+01, -5.026e+01),
    3: (25.634, -4.2945e-01, 1.0353e+00, -3.1071e+00, 3.9021e+00, -1.2854e+00),
    4: (-30.011, -3.0045e-01, 5.8608e-01, -8.5778e-01, 6.4385e-01, -1.9768e-01),
    5: (-9.3281, -2.2896e-01, 1.3145e-01, -4.5937e-02, -1.2399e-02, 5.5338e-03),
    6: (-13.727, -8.4177e-02, -2.12e-02, 1.2202e-02, -9.744e-04, -9.6373e-04),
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
