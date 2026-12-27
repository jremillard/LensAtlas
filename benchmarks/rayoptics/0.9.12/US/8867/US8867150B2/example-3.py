"""US8867150B2/example-3: miniature camera lens, 5 elements, 3.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.058, 0.65, (1.5447, 56.2)),  # 1
    (-9.02, 0.01, None),
    (0.0, 0.09, None),  # 3: stop
    (3.836, 0.3, (1.632, 23.4)),
    (1.586, 0.37, None),  # 5
    (5.559, 0.59, (1.5447, 56.2)),
    (14.763, 0.33, None),
    (-5.429, 0.78, (1.5447, 56.2)),
    (-1.083, 0.05, None),
    (11.291, 0.7, (1.5447, 56.2)),  # 10
    (1.068, 0.69, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.288672, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.25949, -1.0133e-02, -7.317e-05, -2.3761e-02, 2.3962e-02, -1.4905e-02, -6.3995e-04),
    2: (34.446, -2.3942e-02, 1.5587e-01, -3.4038e-01, 3.8751e-01, -2.6947e-01, 8.0574e-02),
    4: (-40.063, -5.3867e-02, 2.7144e-01, -4.0185e-01, 2.3184e-01, -6.9712e-03, -2.8829e-02),
    5: (-5.6465, -3.6735e-03, 1.5984e-01, -1.4018e-01, 2.6575e-02, -3.1314e-02, 4.6107e-02),
    6: (22.441, -9.7452e-02, -1.0596e-02, 9.5993e-02, -1.4519e-01, 1.2204e-01, -4.7878e-02),
    7: (64.043, -6.0378e-02, 2.0747e-02, -3.7375e-02, 1.7684e-02, 5.6102e-03, -3.0805e-03),
    8: (9.4596, 2.1384e-02, 9.0748e-03, -1.25e-02, -2.3154e-03, 4.3863e-03, -7.8189e-04),
    9: (-3.972, -6.9429e-02, 4.7066e-02, -4.2746e-03, 5.2099e-06, -8.9641e-04, 2.0058e-04),
    10: (-70.721, -1.1412e-01, 3.5921e-02, -7.8558e-04, -1.1947e-03, 1.8849e-04, -8.6671e-06),
    11: (-5.8466, -6.2725e-02, 1.8667e-02, -4.3547e-03, 5.4492e-04, -2.4359e-05, -1.8448e-07),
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
