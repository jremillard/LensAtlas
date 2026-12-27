"""US9507127B2/example-17: camera lens, 7 elements, 4.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.0007, 1.0546, (1.5891, 61.1)),  # 1
    (3.9005, 2.5843, None),
    (-15.0634, 3.4999, (1.9037, 31.3)),
    (-8.7725, 0.3, None),
    (17.2957, 2.7, (1.5316, 55.5)),  # 5
    (-11.8924, 0.2, None),
    (0.0, 0.7498, None),  # 7: stop
    (-5.0235, 1.0, (1.6335, 23.6)),
    (-16.8231, 0.59, None),
    (-267.0415, 2.9925, (1.5316, 55.5)),  # 10
    (-8.1372, 0.1072, None),
    (6.5086, 3.75, (1.5891, 61.1)),
    (-8.0207, 0.9221, None),
    (-5.5998, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.68161, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0173158, -7.7815906e-04, 3.3528541e-06, -3.7284573e-06, -4.7668574e-08, 2.1446197e-09, 1.4207732e-09, 7.3117295e-10, -4.9543863e-11, -6.5135012e-13),
    6: (0.2266417, -1.3664459e-04, -1.015289e-04, -6.95661e-08, 4.516524e-07, 9.7363078e-08, 9.1861669e-09, -1.6573302e-09, -7.8632128e-11, 9.3857461e-12),
    8: (-2.1334246, 6.9612534e-03, -3.6910213e-04, 9.4549523e-06, 1.3840763e-06, 9.6156655e-08, -2.2341728e-08, -1.0712261e-09, 4.7216424e-10, -4.2953847e-11),
    9: (-1.0, 8.5746123e-03, 2.301445e-04, 1.4986405e-06, 2.9270849e-07, -2.8393121e-08, -9.1585147e-09, 2.4187792e-10, -1.6925774e-11, -8.1139623e-12),
    10: (0.0, 1.8854236e-03, 3.293568e-04, -1.6818575e-05, -4.879935e-07, -2.5404792e-08, 8.9026158e-10, -4.4499197e-11, 7.6347764e-11, -2.2926178e-12),
    11: (-1.23343205, -6.1902814e-04, -5.8954493e-05, -7.5472047e-07, 6.2055094e-09, -2.4272251e-09, -9.5535688e-10, -4.5057366e-11, -1.8450392e-12, 1.2968772e-12),
    14: (-2.188074, -4.1569538e-03, -5.3601859e-05, -2.100925e-06, -4.8914875e-07, 5.7117921e-08, 2.1857391e-08, -2.5727061e-09, 8.5982306e-11, -6.1070801e-13),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
