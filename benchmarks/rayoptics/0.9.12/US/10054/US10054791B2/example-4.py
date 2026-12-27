"""US10054791B2/example-4: wide-angle lens, 6 elements, 3.379 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.379 / 2.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.3782, 1.0201, (1.77198, 49.64)),  # 1
    (3.4707, 2.4399, None),
    (-891.9862, 1.8921, (1.8061, 40.93)),
    (-10.1687, 2.262, None),
    (0.0, 0.2501, None),  # 5: stop
    (11.989, 0.8, (1.85, 22.84)),
    (7.7518, 2.0614, None),
    (16.61, 2.063, (1.8061, 40.93)),
    (-9.3348, 0.1549, None),
    (7.706, 3.1235, (1.70788, 54.61)),  # 10
    (-5.8063, 0.27, None),
    (-4.8699, 0.8, (1.95906, 17.47)),
    (-39.2316, 4.2683, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (4.000009, -2.0050681e-04, -1.1390021e-04, 3.7236185e-05, -2.8017799e-06, 6.8811735e-09, 7.1620841e-09),
    4: (-0.14980164, -1.8499323e-04, 2.7187491e-05, 7.8688595e-06, -8.1502255e-07, -3.6155519e-08, 4.6971967e-09),
    8: (-3.7418395, 3.0297894e-04, -1.0507689e-04, 2.7014417e-07, 3.9331389e-07, -4.358542e-07, -5.5369866e-09),
    9: (-1.17492582, -8.7593446e-05, -6.1083751e-05, 6.3442454e-07, -8.2423003e-07, -8.3853579e-09, -2.0161176e-09),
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
