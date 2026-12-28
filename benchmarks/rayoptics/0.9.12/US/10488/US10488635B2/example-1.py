"""US10488635B2/example-1: wide-angle lens, 3 elements, 0.65 mm, f/3.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -1.419
STOP = 5
EPD = 0.65 / 3.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.0, 0.3, (1.883, 40.76)),  # 1
    (1.727, 1.13, None),
    (2.028, 2.21, (1.61441, 25.11)),
    (-21.498, 0.71, None),
    (0.0, 0.1, None),  # 5: stop
    (0.797, 1.1, (1.5255, 55.2)),
    (-0.656, 0.05, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.2313e-02, -1.91427e-02, 1.4935e-03),
    4: (0.0, -6.38357e-02, 1.53933e-02, 0.0),
    6: (0.0, -4.1069e-01, 5.39893e-01, 0.0),
    7: (0.0, 2.18638e+00, -7.75462e+00, 1.82742e+01),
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
sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
