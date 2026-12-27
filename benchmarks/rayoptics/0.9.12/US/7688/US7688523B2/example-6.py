"""US7688523B2/example-6: miniature camera lens, 4 elements, 5.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.593, 1.4, (1.5318, 56)),
    (-2.732, 0.22, None),
    (-5.977, 0.55, (1.6147, 25.6)),
    (3.337, 0.71, None),  # 5
    (3.072, 0.68, (1.6147, 25.6)),
    (5.148, 1.07, None),
    (2.977, 0.97, (1.5318, 56)),
    (1.986, 0.8, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.407508, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.504986, -1.82428e-02, -4.70154e-03, -2.69071e-03, 0.0, 0.0),
    3: (-4.64024, -3.27464e-02, 8.81743e-03, -3.99579e-03, 0.0, 0.0),
    4: (12.2431, -1.19046e-02, 4.09868e-02, -1.39908e-02, 2.20502e-03, 0.0),
    5: (0.493645, -4.52343e-02, 3.88576e-02, -1.4695e-02, 4.18316e-03, -6.00899e-04),
    6: (-3.36018, -6.74829e-03, 2.2585e-03, -8.5334e-04, 8.049e-05, 1.123e-06),
    7: (-30.0, 7.23468e-03, -1.9593e-04, -6.57004e-04, 7.4816e-05, -1.735e-06),
    8: (-8.95344, -4.42224e-02, 1.64693e-03, 3.68129e-04, -1.2282e-05, -1.4177e-05),
    9: (-4.95017, -2.75856e-02, 2.53634e-03, -2.86738e-04, 2.0877e-05, -1.153e-06),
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
