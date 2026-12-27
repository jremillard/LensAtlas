"""US9507127B2/example-24: camera lens, 7 elements, 4.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.1852, 0.9, (1.7725, 49.6)),  # 1
    (5.2118, 2.2, None),
    (181.7894, 3.3001, (1.9037, 31.3)),
    (-13.3226, 0.2497, None),
    (19.1714, 3.5893, (1.5316, 55.5)),  # 5
    (-28.7537, 0.2, None),
    (0.0, 0.6999, None),  # 7: stop
    (-7.2635, 0.8, (1.6335, 23.6)),
    (17.258, 0.6, None),
    (272.1485, 2.8007, (1.5316, 55.5)),  # 10
    (-4.7814, 0.1072, None),
    (5.9164, 3.75, (1.618, 63.3)),
    (-9.044, 0.88, None),
    (-4.8863, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.12778, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0, 2.023193e-03, -2.1532615e-03, 1.3362853e-03, -2.3983309e-04, -1.2269021e-05, 7.9043439e-06, 0.0, 0.0, 0.0),
    6: (0.0, 9.0151806e-04, 2.2648824e-03, -6.2436147e-04, -1.5955139e-04, 1.6731799e-04, -6.7753242e-05, 0.0, 0.0, 0.0),
    8: (0.0, -2.2816842e-03, 1.5196477e-03, -1.4255095e-03, -4.7290709e-04, -2.5383382e-04, 2.5844351e-04, -6.7334214e-05, 0.0, 0.0),
    9: (0.0, 3.4645355e-03, -5.6610633e-03, 2.2130224e-03, -9.4394187e-05, 2.9922472e-05, -2.111833e-05, 0.0, 0.0, 0.0),
    10: (0.0, 8.2963625e-05, 3.5717666e-03, -3.3650791e-03, 9.252921e-04, 9.5691356e-04, -3.7697523e-04, -5.924132e-05, 4.1942641e-05, -4.7624463e-06),
    11: (0.0, -4.2897828e-04, -1.9406923e-03, 2.2374942e-03, -1.5260704e-04, -6.0961067e-04, 1.8824154e-04, 5.9566907e-05, -3.5757891e-05, 4.6000623e-06),
    14: (-4.7420961, -3.1161439e-03, -2.963754e-03, -8.9822457e-04, 2.5896394e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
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
