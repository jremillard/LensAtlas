"""US9726867B2/example-7: wide-angle lens, 10 elements, 4.2 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 4.2 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.9687, 1.229, (1.58313, 59.38)),  # 1
    (13.4591, 6.0686, None),
    (722.4131, 1.3505, (1.62041, 60.29)),
    (11.5685, 9.7521, None),
    (-65.7864, 3.6924, (1.59522, 67.74)),  # 5
    (14.1419, 3.9692, (1.7495, 35.28)),
    (-35.3875, 0.2498, None),
    (-26.0952, 0.7999, (1.717, 47.92)),
    (259.3302, 12.7445, None),
    (0.0, 8.9406, None),  # 10: stop
    (13.0008, 3.3275, (1.497, 81.61)),
    (-100.8438, 0.4467, None),
    (342.5252, 0.71, (1.48749, 70.23)),
    (8.9242, 5.7528, (1.497, 81.54)),
    (-16.9831, 0.0998, None),  # 15
    (17.9964, 1.2605, (1.95375, 32.32)),
    (7.7504, 5.0, (1.497, 81.54)),
    (-171.9245, 7.1084, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.2057, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.5039929, -9.7714535e-05, -4.5858523e-05, 1.7394086e-05, -3.7782702e-06, 2.5535682e-07, 1.5140957e-08, -2.727e-09),
    12: (-21.416161, 8.6235246e-05, -3.0804343e-05, 9.0554906e-06, -1.8673177e-06, 1.5269216e-07, -3.1994722e-09, -6.3854889e-10),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
