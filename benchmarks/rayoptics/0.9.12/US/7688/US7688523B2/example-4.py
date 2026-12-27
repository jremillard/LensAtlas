"""US7688523B2/example-4: miniature camera lens, 4 elements, 5.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.259, 1.24, (1.5891, 61.2)),
    (-3.074, 0.1, None),
    (-19.01, 0.53, (1.6889, 31.2)),
    (2.617, 1.02, None),  # 5
    (3.884, 0.71, (1.583, 30)),
    (3.188, 0.57, None),
    (1.727, 1.01, (1.5318, 56)),
    (1.732, 0.8, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.644651, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0806011, -1.697e-02, -3.48063e-03, -4.53912e-03, 0.0, 0.0),
    3: (-7.14429, -2.9326e-02, 7.92943e-03, -6.31331e-03, 0.0, 0.0),
    4: (30.0, -1.54198e-02, 3.42826e-02, -1.38547e-02, 1.51018e-03, 0.0),
    5: (1.00857, -4.3061e-02, 3.62011e-02, -1.63055e-02, 5.4147e-03, -1.19333e-03),
    6: (-7.90859, -3.39286e-03, 1.68555e-03, -8.31128e-04, 8.462e-05, 7.23e-07),
    7: (-30.0, -5.46682e-03, 2.08947e-03, -5.90693e-04, 3.8069e-05, 7.1e-07),
    8: (-5.66586, -4.06529e-02, 3.27737e-03, 4.554e-06, -6.84e-06, 1e-08),
    9: (-5.27519, -2.74649e-02, 2.73935e-03, -2.53683e-04, 1.3941e-05, -2.9e-07),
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
