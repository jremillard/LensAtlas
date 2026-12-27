"""US9335527B2/embodiment-8: camera lens, 9 elements, 4.609 mm, f/3.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.609 / 3.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.5409, 0.5, (1.92286, 20.88)),  # 1: stop
    (13.0148, 2.545, (1.61738, 63.71)),
    (-138.4737, 0.493, None),
    (-60.2075, 0.4, (1.8061, 40.73)),
    (5.3216, 2.042, None),  # 5
    (-310.7674, 0.5951, (1.5147, 63.78)),
    (8.1927, 0.1, None),
    (8.1309, 1.2264, (2.1042, 17.02)),
    (14.4664, 11.458, None),
    (4.4841, 1.606, (1.589, 61.05)),  # 10
    (-12.592, 0.1, None),
    (5.017, 0.9431, (1.6258, 35.74)),
    (54.4772, 0.35, (1.805, 25.45)),
    (3.1378, 4.177, None),
    (32.3776, 1.7196, (1.5312, 56.51)),  # 15
    (-12.6369, 3.781, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.206, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.5e-05, 1.49e-08, -3.76e-10, 0.0),
    6: (10.0, -2.36e-03, 1.3e-04, -2.86e-06, 5.26e-08),
    7: (0.113715, -2.7e-03, 1.57e-04, -3.79e-06, 5.6e-08),
    10: (-0.59372, -3.2e-04, -9.92e-06, 1.23e-05, -1.17e-06),
    11: (-9.68409, 2.46e-04, 7.71e-06, 1.12e-05, -9.04e-07),
    15: (-10.0, 1.22e-03, -1.42e-04, 8.26e-06, -1.72e-07),
    16: (-0.62022, 1.87e-03, -2.11e-04, 1.12e-05, -2.2e-07),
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
