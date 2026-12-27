"""US7474478B2/example-3: miniature camera lens, 4 elements, 4.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.69 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.268, 1.05, (1.5318, 56)),  # 1: stop
    (-2.759, 0.1, None),
    (16.098, 0.6, (1.583, 30)),
    (1.823, 0.7, None),
    (-10.205, 1.14, (1.5318, 56)),  # 5
    (-1.5, 0.1, None),
    (3.58, 0.72, (1.5318, 56)),
    (1.13, 0.63, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.635096, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.80265, -1.7194e-02, 2.50615e-03, -2.07914e-02, 7.60132e-03, 0.0),
    2: (-1.97876, -1.8032e-03, -1.97521e-02, 1.23806e-02, -6.58985e-03, 0.0),
    3: (17.0678, -3.53785e-02, 9.89517e-03, 1.5873e-02, -7.75782e-03, 0.0),
    4: (-2.08066, -2.37477e-02, 1.54202e-02, -5.14227e-04, 2.69461e-03, -1.44926e-03),
    5: (-50.0, 5.43913e-02, -3.13786e-02, 9.67993e-03, -1.63388e-03, 1.53393e-04),
    6: (-5.58262, -2.20273e-02, 1.37175e-02, -4.29377e-03, 1.32089e-03, -1.66477e-04),
    7: (-2.57765, -9.77097e-02, 2.02749e-02, -7.36563e-04, -1.38436e-04, 8.84746e-06),
    8: (-5.03904, -5.85518e-02, 1.33492e-02, -2.37193e-03, 2.64882e-04, -1.24587e-05),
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
