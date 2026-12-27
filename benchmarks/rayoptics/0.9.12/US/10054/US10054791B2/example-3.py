"""US10054791B2/example-3: wide-angle lens, 6 elements, 3.312 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.312 / 2.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.3786, 1.02, (1.58313, 59.38)),  # 1
    (3.2332, 2.583, None),
    (-16.2066, 1.8749, (1.8061, 40.93)),
    (-9.4864, 1.761, None),
    (0.0, 0.25, None),  # 5: stop
    (212.1128, 0.8567, (1.95906, 17.47)),
    (20.7117, 2.0115, None),
    (9.4219, 2.0465, (1.8061, 40.93)),
    (-9.1476, 0.1549, None),
    (9.2275, 3.1492, (1.61881, 63.85)),  # 10
    (-5.042, 0.284, None),
    (-4.1226, 0.7999, (1.95906, 17.47)),
    (-17.3321, 4.1164, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (3.9943054, -3.4305098e-04, -9.8793083e-05, 3.4851534e-05, -2.9967738e-06, -4.512512e-08, 1.8338019e-08),
    4: (-4.2075243, -1.6248734e-04, -1.0979007e-05, 7.7385234e-06, 1.4849994e-07, 1.4258051e-08, 7.2166943e-09),
    8: (-3.8591645, 3.002134e-04, -9.0667963e-05, -1.1500681e-06, 3.8849226e-07, -6.107112e-08, -8.3794403e-08),
    9: (-1.059096017, -1.013901e-04, -6.0973192e-05, -1.7379319e-07, -7.6958361e-07, -1.1377396e-08, -1.5655533e-08),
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
