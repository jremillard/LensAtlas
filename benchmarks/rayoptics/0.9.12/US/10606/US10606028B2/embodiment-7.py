"""US10606028B2/embodiment-7: wide-angle lens, 6 elements, 1.024 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.024 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.382532, 0.41682, (1.535218, 56.11525)),  # 1
    (0.684509, 1.210751, None),
    (3.903262, 1.228225, (1.631979, 21.5)),
    (-95.504, 0.18317, None),
    (0.0, -0.00764, None),  # 5: stop
    (1.396343, 0.628157, (1.535218, 56.11525)),
    (-1.64536, 0.154811, None),
    (-3.02744, 0.157977, (1.631979, 21.5)),
    (1.984331, 0.097671, None),
    (2.131563, 0.615591, (1.690034, 52.75338)),  # 10
    (-2.06191, 0.094703, None),
    (-6.48919, 0.45598, (1.631979, 21.5)),
    (19.07593, 0.473093, None),
    (0.0, 0.21, (1.523303, 54.5172)),
    (0.0, 0.3, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-9.73244, 2.402933e-03, -1.379539e-03, 2.07547e-04),
    2: (-0.85349, 6.3876555e-02, 3.571116e-02, -2.0684e-04),
    3: (4.867885, -4.1567994e-02, 1.5002997e-02, -1.4550848e-02),
    4: (6038.831, -9.88572e-02, 2.0202594e-01, -3.0430681e-02),
    6: (-2.10098, -5.3413827e-02, 1.5023631e-01, -7.1715882e-02),
    7: (-0.47893, 8.943646e-03, -2.6592563e-02, -2.0483234e-02),
    8: (-24.0194, -4.2282039e-02, -4.2249813e-02, -1.5725082e-01),
    9: (-6.73803, 1.6119583e-01, -1.6968794e-01, 6.3545486e-02),
    10: (-1.28606, -2.1737343e-02, 3.4506867e-02, -7.0480461e-02),
    11: (2.087706, 2.5772038e-02, 6.5052418e-02, -4.7837613e-02),
    12: (-34.4335, -2.4872652e-01, 1.3127349e-01, -3.5182558e-02),
    13: (245.3055, -9.1271187e-02, 1.0886297e-01, -2.167017e-03),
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
print(json.dumps(out))
