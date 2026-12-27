"""US8913155B2/example-4: miniature camera lens, 5 elements, 4.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (2.37, 0.54, (1.53463, 56.22)),
    (-10.791, 0.1, None),
    (5.783, 0.32, (1.61417, 25.64)),
    (1.834, 0.27, None),  # 5
    (4.208, 0.41, (1.53463, 56.22)),
    (26.084, 0.75, None),
    (-2.058, 0.61, (1.53463, 56.22)),
    (-1.099, 0.37, None),
    (6.917, 0.62, (1.53463, 56.22)),  # 10
    (1.34, 0.75, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.133, 3.74182e-03, -5.38332e-03, -1.74089e-03, 0.0, 0.0),
    3: (-104.892, 7.62554e-03, 3.09561e-02, -4.55914e-02, 1.86478e-02, 0.0),
    4: (-44.64, -3.2984e-02, 1.41861e-01, -1.36131e-01, 4.51274e-02, 0.0),
    5: (-8.078, 1.27253e-02, 8.92795e-02, -8.14523e-02, 2.29761e-02, 0.0),
    6: (-50.577, 1.0305e-02, -3.04839e-02, 3.93565e-02, -1.141e-02, 0.0),
    7: (23.445, -1.96826e-02, 6.03505e-03, -1.33385e-02, 7.68778e-03, 0.0),
    8: (-0.44, -9.05605e-04, 9.89771e-04, 6.3607e-03, -3.53082e-03, -2.89391e-05),
    9: (-1.675, 1.44462e-02, -2.25241e-02, 9.92328e-03, 1.68107e-03, -7.91075e-04),
    10: (-263.448, -2.35713e-02, 1.46792e-03, 5.87665e-04, -8.69496e-05, 3.41047e-06),
    11: (-7.42, -3.00602e-02, 5.24587e-03, -7.6671e-04, 6.31754e-05, -2.03611e-06),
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
