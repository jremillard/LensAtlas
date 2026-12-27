"""US7218461B2/example-1: miniature camera lens, 3 elements, 3.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.171, 0.89, (1.5318, 56)),  # 1
    (2.741, 0.11, None),
    (0.0, 0.52, None),  # 3: stop
    (-1.222, 0.95, (1.5318, 56)),
    (-0.905, 0.7, None),  # 5
    (-1.132, 0.82, (1.583, 30)),
    (-4.865, 0.428582, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.14588, 7.6185e-03, -4.9029e-02, 9.2173e-02, 8.99e-03, -1.6686e-01, 1.2188e-01),
    2: (8.0669, -1.0959e-03, 1.5797e-01, -7.7762e-01, 1.3331e+00, -2.0684e-04, 0.0),
    4: (0.80013, -2.13e-01, -3.3363e-01, 6.9469e-01, -1.1411e+00, -8.0813e-01, 0.0),
    5: (-2.1581, -2.2903e-01, 9.0246e-02, -4.752e-02, 2.7965e-03, 2.1947e-02, 0.0),
    6: (-1.2632, 1.1043e-01, -1.6395e-02, 3.7486e-04, -2.7429e-04, 7.4365e-05, 0.0),
    7: (-42.702, -7.6676e-02, 2.4897e-02, -4.5891e-03, 2.6122e-04, -2.3638e-06, 0.0),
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
