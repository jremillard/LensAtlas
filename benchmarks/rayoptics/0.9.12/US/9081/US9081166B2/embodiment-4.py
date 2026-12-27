"""US9081166B2/embodiment-4: camera lens, 10 elements, 1 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 1.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5763, 0.1603, (1.713, 53.9)),  # 1
    (4.0248, 0.0024, None),
    (0.7508, 0.0959, (1.713, 53.9)),
    (-15.904, 0.023, (1.76182, 26.6)),
    (0.5845, 0.0202, None),  # 5
    (0.7124, 0.017, (1.69384, 53.1)),
    (0.9065, 0.0303, None),
    (1.2714, 0.0182, (1.48749, 70.4)),
    (0.4086, 0.1698, None),
    (0.0, 0.0623, None),  # 10: stop
    (0.7752, 0.0469, (1.59349, 67)),
    (-1.7151, 0.0181, None),
    (-2.4585, 0.0146, (1.61035, 57.9)),
    (0.4602, 0.0747, None),
    (0.4001, 0.1529, (1.48749, 70.4)),  # 15
    (0.4697, 0.0173, None),
    (0.6144, 0.176, (1.8208, 42.7)),
    (-0.854, 0.0714, None),
    (-0.3446, 0.0146, (1.76182, 26.6)),
    (-1.7652, 0.136073, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -1.54943e+00, 8.20887e+00, -7.0566e+02, 1.71375e+04, -2.02551e+05, 9.29483e+05),
    13: (0.0, 1.37811e+00, 1.79304e+02, -1.36859e+04, 3.9981e+05, -4.15966e+06, 0.0),
    14: (0.0, 1.19153e-01, 2.39605e+02, -1.94738e+04, 6.34597e+05, -7.33098e+06, 0.0),
    17: (0.0, -5.12323e-02, -7.94354e+01, 3.69661e+03, -8.12533e+04, 6.49584e+05, 0.0),
    18: (0.0, -1.20989e+00, -1.16894e+02, 3.99049e+03, -7.74948e+04, 5.72833e+05, 0.0),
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
