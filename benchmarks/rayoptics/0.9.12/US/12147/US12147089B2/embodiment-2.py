"""US12147089B2/embodiment-2: miniature camera lens, 7 elements, 4.785 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.785 / 1.7
HALF_FIELD = 39.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.451, None),  # 1: stop
    (2.129, 0.815, (1.5444, 55.82)),
    (12.14, 0.07, None),
    (9.407, 0.25, (1.67, 19.39)),
    (5.327, 0.455, None),  # 5
    (-43.956, 0.338, (1.6153, 25.94)),
    (-39.7, 0.137, None),
    (-65.714, 0.361, (1.67, 19.39)),
    (20.997, 0.153, None),
    (-5.607, 0.559, (1.5444, 55.82)),  # 10
    (-7.538, 0.03, None),
    (1.774, 0.613, (1.5444, 55.82)),
    (4.67, 0.763, None),
    (-5.049, 0.5, (1.5346, 55.69)),
    (5.024, 0.504, None),  # 15
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 2.8041e-02, -1.4977e-01, 4.1061e-01, -6.8734e-01, 7.2482e-01, -4.8605e-01, 2.0082e-01, -4.6701e-02, 4.6739e-03),
    3: (0.0, -7.3604e-02, 6.5443e-02, 6.7393e-03, -1.0384e-01, 1.3862e-01, -1.0089e-01, 4.3622e-02, -1.0449e-02, 1.0723e-03),
    4: (0.0, -9.5229e-02, 9.8956e-02, 1.063e-02, -1.5129e-01, 1.9493e-01, -1.2832e-01, 4.7043e-02, -8.3977e-03, 5.0794e-04),
    5: (0.0, -2.4139e-02, -1.1252e-01, 6.5902e-01, -1.6878e+00, 2.5829e+00, -2.4955e+00, 1.4976e+00, -5.1149e-01, 7.6725e-02),
    6: (0.0, -4.9258e-02, 5.4792e-02, -2.2122e-01, 4.0402e-01, -5.0076e-01, 4.0793e-01, -2.2157e-01, 8.1671e-02, -1.5773e-02),
    7: (0.0, -9.6556e-02, 2.6561e-01, -6.3351e-01, 7.9308e-01, -4.7077e-01, -8.6823e-02, 2.9983e-01, -1.597e-01, 2.8135e-02),
    8: (0.0, -2.2366e-01, 7.562e-01, -2.2742e+00, 4.5495e+00, -6.0766e+00, 5.3544e+00, -3.0064e+00, 9.7844e-01, -1.4085e-01),
    9: (0.0, -1.4648e-01, 4.0393e-01, -8.6292e-01, 1.0729e+00, -8.2212e-01, 4.0186e-01, -1.2296e-01, 2.1512e-02, -1.6412e-03),
    10: (0.0, 4.1119e-02, 1.8692e-01, -5.0637e-01, 5.6508e-01, -3.5183e-01, 1.3292e-01, -3.0491e-02, 3.9185e-03, -2.1641e-04),
    11: (-4.3363, -1.0323e-01, -9.7298e-03, 1.3899e-01, -1.719e-01, 1.1063e-01, -4.0734e-02, 8.6166e-03, -9.7793e-04, 4.6322e-05),
    12: (-1.6207, -8.7712e-02, -4.1692e-02, 4.1467e-02, -8.8564e-03, -4.7645e-03, 3.2252e-03, -7.6263e-04, 8.3391e-05, -3.5435e-06),
    13: (0.0, 1.5583e-01, -2.6344e-01, 1.8945e-01, -8.5069e-02, 2.5099e-02, -4.8353e-03, 5.8119e-04, -3.9288e-05, 1.1353e-06),
    14: (0.0, -7.2507e-03, -2.1057e-02, -2.7486e-02, 3.3429e-02, -1.3788e-02, 2.9469e-03, -3.5165e-04, 2.2296e-05, -5.8686e-07),
    15: (0.0, -3.1323e-02, -2.0139e-02, 9.2179e-03, -1.5341e-03, 1.0732e-04, -3.2859e-07, -3.408e-07, 1.2671e-08, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
