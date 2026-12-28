"""US8670192B2/example-14: camera lens, 5 elements, 5.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.7499, 1.196, (1.62041, 60.3)),  # 1
    (3.5117, 1.1482, None),
    (5.8779, 3.4859, (1.788, 47.4)),
    (-6.926, 0.5203, None),
    (0.0, 1.7679, None),  # 5: stop
    (-8.3685, 0.7, (1.61396, 25.5)),
    (4.3815, 0.15, None),
    (5.1185, 1.8, (1.53389, 56)),
    (-7.4307, 0.2, None),
    (5.6183, 1.4002, (1.53389, 56)),  # 10
    (-89.1466, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.892, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.9647839e-03, -7.8432787e-04, -6.6235359e-04, -1.6300405e-04, -1.9360412e-06, 2.1726026e-05, -4.1718846e-05, -9.7049178e-06),
    7: (-1.0, 1.2253061e-03, -6.9892884e-04, 1.1859474e-04, 1.2369374e-04, -1.6529863e-04, -2.125975e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -7.0640648e-04, 3.4462725e-03, -6.7297913e-06, -3.9840963e-05, -5.9385381e-06, 9.7202452e-06, -2.1000509e-05, -2.535843e-06),
    9: (-6.247, -1.5746642e-03, -7.6628348e-04, -7.2953797e-05, 2.007154e-04, -1.2016458e-04, 4.3753765e-05, 0.0, 0.0),
    10: (-1.0, -1.3476359e-03, 1.1801481e-04, 8.0031161e-05, -1.7330647e-05, -8.1174407e-05, -4.7738318e-05, 0.0, 0.0),
    11: (-1.0, -1.4118633e-03, -3.4514338e-04, -8.7575651e-05, -9.5907359e-05, -9.6026604e-05, -1.4952729e-05, 0.0, 0.0),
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
