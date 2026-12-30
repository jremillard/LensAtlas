"""Projection lens with an image inside, 16 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, 0.0, 0.002649365129538, 0.0, -4.491470147814e-05, 0.0, 6.885310633761e-08, 0.0, 1.443223577451e-08, 0.0, -2.60755999957e-11, 0.0, -7.350641231103e-12, 0.0, 1.72165585806e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, 0.001664024848793, 0.0, -4.274549643876e-05, 0.0, 2.323222315516e-05, 0.0, -3.103045507732e-07, 0.0, -6.672884634866e-08, 0.0, -1.806402706529e-09, 0.0, 2.563687740837e-10, 0.0, 0.0, 0.0, 0.0),
    14: (-0.548704336, 0.001853827571488, 0.01419023202978, -0.005973482676195, -0.001082291863847, 0.001142169527966, -0.0006315283417514, 0.0002279945116005, 0.0001159794811555, -0.0001110221629935, 1.970336882685e-06, 1.662530441335e-05, -2.22318552141e-06, -1.239657189713e-06, 2.332841734569e-07, 4.702503482364e-08, -1.027320729267e-08, -7.270947706602e-10, 1.714729447122e-10),
    15: (-0.264012883, 0.001241566222399, 0.01487003856475, 0.002691814600881, -0.005356500596335, -0.0001776210920103, 0.001574070851043, -0.0003638062013848, -0.0002057973139855, 9.366928262557e-05, 9.090028527954e-06, -9.984943221188e-06, 4.273203147137e-07, 5.396853640766e-07, -6.011836164277e-08, -1.448999557441e-08, 2.247329346777e-09, 1.520370138645e-10, -2.880011567855e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.8669, 0.4697, 1.6779),  # 1
    (5.0221, 1.6247, None),
    (10.8456, 0.4695, 1.89286),
    (3.4009, 2.1133, None),
    (-5.2458, 0.4692, 1.72916),  # 5
    (54.7851, 0.4713, None),
    (-13.4414, 3.0143, 1.85025),
    (-7.0612, 0.0934, None),
    (9.4758, 1.0823, 1.804),
    (-29.2741, 7.0431, None),  # 10
    (23.7878, 0.3756, 1.84666),
    (4.5246, 2.8043, 1.59282),
    (-5.8404, 3.6293, None),
    (-13.6687, 1.409, 1.58313),
    (-4.7778, 0.0935, None),  # 15
    (8.5114, 2.0742, 1.497),
    (-45.0381, 8.5031, None),
    (-5.6412, 0.9394, 1.8),
    (21.4451, 0.2625, None),
    (28.6338, 3.6946, 1.54072),  # 20
    (-5.7519, 0.0465, None),
    (12.1571, 1.9257, 1.8),
    (-55.8535, 8.5163, None),
    (0.0, 0.9392, None),
    (-4.3058, 1.5784, 1.84666),  # 25
    (14.6868, 0.1857, None),
    (-898.3003, 2.5462, 1.59282),
    (-7.508, 0.0473, None),
    (30.1814, 2.1192, 1.53775),
    (-7.3233, 0.0472, None),  # 30
    (10.0081, 1.5265, 1.6968),
    (0.0, 1.7842, None),
    (0.0, 8.6862, 1.63854),
    (0.0, 2.6301, None),
    (0.0, 0.5165, 1.51633),  # 35
    (0.0, 0.0, None),  # 36
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
