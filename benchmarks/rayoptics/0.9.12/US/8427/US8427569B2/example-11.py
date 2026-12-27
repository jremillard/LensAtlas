"""US8427569B2/example-11: miniature camera lens, 5 elements, 4.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.163, 0.7, (1.5447, 56.2)),  # 1
    (-12.492, 0.02, None),
    (0.0, 0.07, None),  # 3: stop
    (4.601, 0.3, (1.632, 23.4)),
    (1.825, 0.43, None),  # 5
    (-12.506, 0.72, (1.5447, 56.2)),
    (-2.735, 0.67, None),
    (-1.668, 0.66, (1.5447, 56.2)),
    (-1.09, 0.56, None),
    (-3.894, 0.45, (1.5447, 56.2)),  # 10
    (2.247, 0.6, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.374489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.14354, -1.4937e-03, -5.1668e-04, -3.069e-03, 1.9585e-03, 2.3605e-03, -3.6969e-03),
    2: (-2.7713, 2.3422e-02, -6.6611e-03, -1.2764e-03, -2.2454e-03, -1.7472e-02, 3.0397e-03),
    4: (-3.301, -5.2646e-02, 6.1218e-02, -3.6958e-02, -2.8962e-02, -1.9938e-02, 3.7629e-02),
    5: (-5.5216, 2.496e-02, 3.7355e-02, -1.1583e-02, -2.1095e-02, -5.9217e-03, 1.8585e-02),
    6: (-30.0, -3.0159e-02, 1.4241e-03, 2.1189e-02, 4.6808e-03, 2.3785e-03, -3.1313e-03),
    7: (1.1492, -1.5511e-02, 1.4712e-03, 3.409e-04, 1.8102e-03, 3.573e-04, 7.4345e-04),
    8: (-0.025289, -2.0414e-02, 2.1106e-02, 3.0398e-03, -2.0563e-03, 3.3434e-04, 1.4615e-04),
    9: (-2.5566, -7.6664e-02, 2.6939e-02, -1.7333e-03, 9.4557e-05, -3.6312e-05, -3.2167e-06),
    10: (-30.0, -4.0555e-02, 6.9364e-03, -8.5151e-05, -1.2705e-04, 2.248e-05, -1.3347e-06),
    11: (-12.319, -3.1415e-02, 4.5904e-03, -7.2751e-04, 8.2796e-05, -6.1047e-06, 2.1809e-07),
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
