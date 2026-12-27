"""US9277106B2/embodiment-2: camera lens, 5 elements, 20.6 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 20.6 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1022.39, 1.14, (1.729, 54.04)),  # 1
    (-35.21, 1.06, None),
    (0.0, 3.75, None),  # 3: stop
    (-6.33, 1.1, (1.689, 31.16)),
    (-21.32, 0.35, None),  # 5
    (-22.09, 4.0, (1.729, 54.67)),
    (-10.12, 0.2, None),
    (20.82, 4.5, (1.821, 42.71)),
    (-20.92, 1.2, None),
    (-137.97, 0.85, (1.847, 23.78)),  # 10
    (21.11, 18.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.4483e-04, -1.2417e-05, 1.7909e-07, -2.3036e-08),
    2: (0.0, -2.1682e-04, -1.0593e-05, -2.0068e-07, -9.3799e-09),
    4: (0.2059, -2.3613e-04, 5.5588e-06, -6.0342e-08, -1.2556e-08),
    5: (0.0, -4.1063e-04, 8.9373e-06, -2.0856e-07, 2.0976e-09),
    8: (1.5894, -9.6629e-05, 1.7726e-07, -1.8341e-09, 1.0548e-11),
    9: (0.0, 6.9063e-05, -2.7205e-07, 7.8691e-10, 1.224e-11),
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
