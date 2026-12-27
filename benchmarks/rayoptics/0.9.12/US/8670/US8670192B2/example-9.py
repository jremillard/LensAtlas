"""US8670192B2/example-9: camera lens, 5 elements, 5.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-9.4301, 1.196, (1.48749, 70.2)),  # 1
    (3.4141, 2.0362, None),
    (5.8387, 3.4859, (1.755, 52.3)),
    (-7.655, -0.0038, None),
    (0.0, 1.7993, None),  # 5: stop
    (-3.9967, 0.7, (1.61396, 25.5)),
    (5.6042, 0.15, None),
    (4.9902, 1.8691, (1.53389, 56)),
    (-6.0554, 0.2, None),
    (5.0862, 1.4002, (1.53389, 56)),  # 10
    (74.9993, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.6104, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.1869563e-04, -6.5536129e-04, -6.6240892e-04, -1.6041917e-04, 2.464778e-05, 3.5090119e-05, -3.1859105e-05, -1.9862309e-06),
    7: (-1.0, 6.9153266e-04, -1.0025523e-03, 6.0242397e-05, 1.5294276e-04, -7.9734979e-05, -1.8833267e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 4.2516609e-04, 3.7182543e-03, 1.5985155e-05, -4.8259166e-05, -1.0026883e-05, 7.7639222e-06, -1.507341e-05, 3.8485476e-06),
    9: (-6.247, -2.9256157e-03, -1.2205174e-03, -1.0665609e-04, 2.2736747e-04, -1.3698269e-05, 6.436797e-05, 0.0, 0.0),
    10: (-1.0, -2.207132e-03, 3.3674072e-04, 4.3155583e-05, -9.7597209e-06, -1.2584054e-05, 4.5692829e-06, 0.0, 0.0),
    11: (-1.0, 1.1788886e-03, 4.9143804e-05, 1.0595181e-04, -2.6838948e-05, -2.4672577e-05, 5.3531323e-06, 0.0, 0.0),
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
