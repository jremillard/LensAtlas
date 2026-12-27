"""US7215492B2/example-6: miniature camera lens, 4 elements, 4.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.62 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (2.149, 0.78, (1.58913, 61.2)),
    (7.609, 0.65, None),
    (-5.729, 0.6, (1.583, 30)),
    (4.687, 0.26, None),  # 5
    (15.498, 2.1, (1.5318, 56)),
    (-0.808, 0.1, None),
    (-108.526, 0.7, (1.583, 30)),
    (0.846, 1.0, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 10
    (0.0, 0.192695, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.9569, -1.5345e-02, 2.8133e-03, -1.0105e-02, 0.0, 0.0),
    3: (45.533, -1.0444e-03, 4.024e-03, 0.0, 0.0, 0.0),
    4: (1.2936, -7.0797e-02, 4.5879e-03, -6.3505e-03, 0.0, 0.0),
    5: (-21.825, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.2038, -5.7612e-02, 1.931e-02, -4.146e-03, 3.0081e-04, 2.7275e-05),
    8: (-50.0, -1.8414e-02, 8.1939e-03, -1.7858e-03, 1.6382e-04, -4.9007e-06),
    9: (-6.2408, -2.8668e-02, 7.735e-03, -1.1599e-03, 6.7365e-05, -1.0856e-06),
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
