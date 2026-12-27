"""US10698177B2/table-5: camera lens, 5 elements, 11 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.894, None),  # 1: stop
    (2.395, 1.13, (1.544, 55.95)),
    (5.427, 0.05, None),
    (4.083, 0.659, (1.544, 55.95)),
    (84.737, 0.049, None),  # 5
    (-13.241, 0.249, (1.636, 23.97)),
    (5.95, 1.761, None),
    (-5.065, 0.271, (1.544, 55.95)),
    (13.642, 1.13, None),
    (20.627, 0.613, (1.636, 23.97)),  # 10
    (281.873, 0.1, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 2.782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.187, -6.61e-03, 2.46e-03, -6.29e-04, 0.0, 0.0, 0.0),
    3: (0.0, -6.25e-03, -5.8e-03, 1.01e-03, 0.0, 0.0, 0.0),
    4: (0.927, 7.86e-03, -1.11e-02, 7.96e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.42e-03, -4.58e-03, 3.61e-04, 0.0, 0.0, 0.0),
    6: (0.0, 2.54e-02, -1.58e-03, -1.92e-03, 6.51e-04, 0.0, 0.0),
    7: (12.3, 3.3e-02, 2.14e-02, -1.64e-02, 3.88e-03, 0.0, 0.0),
    8: (0.0, 4.27e-02, -3.95e-02, 9.15e-03, -1.26e-03, -5.58e-04, 0.0),
    9: (0.0, 5.42e-02, -2.58e-02, 6.99e-03, -1.94e-03, 2.32e-04, 0.0),
    10: (0.0, -1.78e-02, 6.69e-03, 1.03e-05, -2.28e-04, 4.38e-05, -3.89e-06),
    11: (0.0, -2.45e-02, 7.17e-03, -1.73e-03, 4.24e-04, -4.12e-05, 1.17e-08),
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
