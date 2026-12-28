"""US10551617B2/example-3: miniature camera lens, 3 elements, 3.25 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -4.377
STOP = 1
EPD = 3.25 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.108, 1.67, (1.497, 81.54)),
    (-1.372, 0.05, None),
    (-1.247, 0.3, (1.63387, 23.38)),
    (-1.147, 0.5, (1.68948, 31.02)),  # 5
    (-2.255, 2.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.183, 4.82992e-03, 7.27948e-03, -1.01893e-02),
    3: (-1.251, 9.05011e-02, -6.32413e-02, -9.77958e-03),
    4: (-0.174, 1.50072e-01, -2.2385e-02, 3.63989e-03),
    5: (-5.311, -1.10811e-01, 8.05052e-02, -1.12041e-01),
    6: (-2.916, 1.66386e-02, 3.46597e-03, 2.78824e-03),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
