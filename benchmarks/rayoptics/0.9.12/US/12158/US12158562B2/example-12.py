"""US12158562B2/example-12: miniature camera lens, 7 elements, 6.52 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 6.52 / 1.88
HALF_FIELD = 42.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.675, None),  # 1: stop
    (2.5037, 0.95, (1.535, 55.69)),
    (9.4252, 0.075, None),
    (8.3012, 0.3, (1.671, 19.24)),
    (4.9847, 0.577, None),  # 5
    (20.1661, 0.57, (1.639, 23.52)),
    (37.0941, 0.41, None),
    (300.0, 0.38, (1.671, 19.24)),
    (150.0, 0.2, None),
    (-17.8619, 0.59, (1.535, 55.69)),  # 10
    (71.8823, 0.35, None),
    (2.8991, 0.61, (1.535, 55.69)),
    (12.6423, 0.78, None),
    (200.0, 0.74, (1.535, 55.69)),
    (2.763, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5617, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.06559647, -3.622995e-03, 1.284925e-02, -1.65038e-02, 1.293473e-02, -6.474105e-03, 2.107113e-03, -4.347018e-04, 5.170129e-05, -2.775357e-06),
    3: (3.373606, -3.021866e-02, 1.507049e-02, 2.168505e-03, -6.92034e-03, 4.035987e-03, -1.234853e-03, 2.20037e-04, -2.249453e-05, 1.041022e-06),
    4: (5.446008, -4.677377e-02, 4.052419e-02, -2.709334e-02, 2.009842e-02, -1.310021e-02, 5.934195e-03, -1.646811e-03, 2.528897e-04, -1.646062e-05),
    5: (-16.14489, -2.650981e-03, 1.060651e-02, 1.273388e-02, -3.723402e-02, 4.430638e-02, -2.999124e-02, 1.200049e-02, -2.64937e-03, 2.534405e-04),
    6: (0.0, -1.395483e-02, -1.357462e-02, 1.303593e-02, 3.447257e-04, -1.32819e-02, 1.249145e-02, -5.393915e-03, 1.159555e-03, -9.771781e-05),
    7: (0.0, -2.425851e-02, 1.963438e-02, -4.243366e-02, 4.546734e-02, -2.840515e-02, 1.028941e-02, -2.016579e-03, 1.661961e-04, 6.585034e-07),
    8: (0.0, 1.450465e-02, -7.914245e-02, 9.353477e-02, -7.349787e-02, 3.824283e-02, -1.328319e-02, 2.97108e-03, -3.87634e-04, 2.205833e-05),
    9: (0.0, 3.737528e-02, -6.679671e-02, 4.539705e-02, -1.973313e-02, 5.601224e-03, -1.000972e-03, 1.043858e-04, -5.429864e-06, 8.963378e-08),
    10: (21.20202, 1.15029e-02, -2.246164e-02, 1.0095e-02, -2.253759e-03, 2.971199e-04, -2.401025e-05, 1.167165e-06, -3.166609e-08, 3.773506e-10),
    11: (0.0, -7.054485e-02, 2.181379e-02, -6.117806e-03, 1.67998e-03, -3.068209e-04, 3.356292e-05, -2.13803e-06, 7.346197e-08, -1.057438e-09),
    12: (-1.015134, -2.728812e-02, 1.745532e-03, -1.081321e-03, 2.474103e-04, -2.463176e-05, 1.268196e-06, -3.393399e-08, 4.090588e-10, -1.299859e-12),
    13: (-13.30507, 3.323277e-02, -1.382059e-02, 2.419262e-03, -2.59246e-04, 1.813305e-05, -8.040351e-07, 2.025658e-08, -2.137944e-10, -1.848109e-13),
    14: (0.0, -6.846539e-02, 2.166921e-02, -3.801547e-03, 4.257443e-04, -3.142447e-05, 1.523771e-06, -4.674747e-08, 8.224522e-10, -6.31424e-12),
    15: (-8.638365, -3.552604e-02, 9.524208e-03, -1.728724e-03, 2.036258e-04, -1.560173e-05, 7.65715e-07, -2.305663e-08, 3.861371e-10, -2.745359e-12),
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
