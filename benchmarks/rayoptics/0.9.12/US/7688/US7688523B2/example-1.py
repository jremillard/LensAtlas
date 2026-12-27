"""US7688523B2/example-1: miniature camera lens, 4 elements, 5.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.784, 1.14, (1.5318, 56)),
    (-2.998, 0.08, None),
    (-7.95, 0.43, (1.583, 30)),
    (2.776, 1.26, None),  # 5
    (3.909, 0.74, (1.583, 30)),
    (3.506, 0.66, None),
    (1.639, 0.88, (1.5318, 56)),
    (1.561, 1.0, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.418177, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.608738, -1.78366e-02, -5.79114e-03, -4.77552e-03, 0.0, 0.0),
    3: (-8.01419, -2.48068e-02, 5.6121e-03, -5.72821e-03, 0.0, 0.0),
    4: (3.05973, -6.31504e-03, 3.60684e-02, -1.42816e-02, 1.91511e-03, 0.0),
    5: (1.59232, -3.85594e-02, 3.57031e-02, -1.37702e-02, 3.64593e-03, -8.08998e-04),
    6: (-3.84979, -6.79636e-03, 1.29538e-03, -9.04145e-04, 1.15304e-04, -2.404e-06),
    7: (-30.0, 4.68503e-03, -1.16936e-03, -3.829e-04, 7.1042e-05, -3.561e-06),
    8: (-4.64748, -2.54381e-02, 1.89062e-03, 2.7271e-05, -3.963e-06, -5.6e-08),
    9: (-4.31928, -1.93208e-02, 1.746e-03, -1.64924e-04, 1.4114e-05, -4.7e-07),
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
