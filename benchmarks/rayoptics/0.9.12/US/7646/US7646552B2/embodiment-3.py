"""US7646552B2/embodiment-3: miniature camera lens, 4 elements, 4.383 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.383 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.68, 0.747, (1.571, 63.1)),  # 1: stop
    (-9.36, 0.08, None),
    (-10.978, 0.38, (1.614, 25.6)),
    (4.397, 0.774, None),
    (-1.464, 0.4, (1.744, 28)),  # 5
    (-1.635, 0.265, None),
    (2.649, 0.835, (1.544, 56.1)),
    (1.868, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.945, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.2067, 1.1834e-02, -4.7335e-03, -5.1405e-02, 5.4802e-02, -5.7717e-02, 0.0),
    2: (15.0, -3.1159e-02, -7.1445e-02, -1.6981e-02, 8.6741e-02, -6.2346e-02, 0.0),
    3: (0.0, 6.1932e-02, -9.3989e-02, 3.8195e-02, 1.1157e-01, -6.8592e-02, 0.0),
    4: (10.471, 9.3357e-02, -3.4301e-02, 8.9446e-03, 3.6636e-02, 1.165e-02, 0.0),
    5: (-7.3288, -1.581e-01, 1.8967e-02, -7.1613e-02, 9.1624e-02, -5.8993e-02, 0.0),
    6: (-0.55331, 9.156e-03, -2.966e-02, 1.5417e-02, 3.1789e-03, 9.3646e-04, 0.0),
    7: (-21.78, -1.0012e-01, 3.0636e-02, -4.7768e-03, 4.3308e-04, -9.7167e-06, -1.5359e-06),
    8: (-10.059, -5.6743e-02, 1.1709e-02, -2.7393e-03, 3.0524e-04, -1.038e-05, -1.1672e-06),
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
