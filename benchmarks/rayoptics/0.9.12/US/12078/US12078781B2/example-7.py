"""US12078781B2/example-7: camera lens, 9 elements, 31.17 mm, f/3.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 31.17 / 3.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-34.3887, 1.52, (1.6935, 53.2)),  # 1
    (15.0, 2.3, None),
    (17.2987, 2.78, (1.89286, 20.36)),
    (-71.2257, 2.84, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.8926, 3.0, (1.8061, 40.73)),
    (-15.0, 0.5, None),
    (-29.6707, 1.0, (2.1042, 17.02)),
    (37.724, 6.23, (1.43875, 94.66)),
    (-11.0, 0.1, None),  # 10
    (-454.0531, 4.45, (1.816, 46.62)),
    (-14.9999, 1.5, None),
    (34.4034, 0.7, (1.91082, 35.25)),
    (15.0, 13.93, None),
    (426.0337, 1.11, (2.0509, 26.94)),  # 15
    (15.0, 5.2, (2.1042, 17.02)),
    (104.522, 20.86, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.02436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 6.4700613e-04, -2.3286621e-05, 6.2518974e-07, -9.0945153e-09, -4.5966648e-11, 3.5302045e-12, -3.3846493e-14),
    2: (0.0, 6.1666034e-04, -2.004112e-05, 3.03478e-07, 3.7338917e-09, -3.0068723e-10, 5.39732e-12, -3.0028815e-14),
    6: (0.0, -1.8751975e-05, -4.4756989e-06, 3.2051659e-07, -8.6836156e-09, -3.1960964e-10, 2.0533008e-11, -3.0659933e-13),
    7: (0.0, 2.8918021e-04, -9.927082e-07, 1.5664277e-07, -3.8562553e-09, -4.4144242e-11, 3.5014115e-12, -4.5253572e-14),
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
