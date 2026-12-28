"""US12158562B2/example-2: miniature camera lens, 6 elements, 6.56 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 6.56 / 1.88
HALF_FIELD = 42.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6751, None),  # 1: stop
    (2.516, 0.9607, (1.535, 55.69)),
    (9.5376, 0.0769, None),
    (8.273, 0.3065, (1.671, 19.24)),
    (4.9805, 0.578, None),  # 5
    (21.0989, 0.5732, (1.639, 23.52)),
    (34.6805, 0.4062, None),
    (0.0, 0.3805, (1.671, 19.24)),
    (0.0, 0.207, None),
    (-17.6218, 0.5904, (1.535, 55.69)),  # 10
    (69.353, 0.3598, None),
    (2.8996, 0.6192, (1.535, 55.69)),
    (12.5789, 0.7743, None),
    (285.0821, 0.7442, (1.535, 55.69)),
    (2.8211, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5743, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.06840266, -3.614648e-03, 1.284345e-02, -1.650466e-02, 1.293458e-02, -6.474139e-03, 2.107104e-03, -4.347032e-04, 5.170071e-05, -2.775596e-06),
    3: (3.720297, -3.022128e-02, 1.507355e-02, 2.169403e-03, -6.920066e-03, 4.036076e-03, -1.234824e-03, 2.200466e-04, -2.249134e-05, 1.042088e-06),
    4: (5.392084, -4.677232e-02, 4.05217e-02, -2.70942e-02, 2.009815e-02, -1.31003e-02, 5.93417e-03, -1.646818e-03, 2.528877e-04, -1.646114e-05),
    5: (-16.20463, -2.64782e-03, 1.060948e-02, 1.273534e-02, -3.723349e-02, 4.430654e-02, -2.99912e-02, 1.20005e-02, -2.649372e-03, 2.534386e-04),
    6: (0.0, -1.386704e-02, -1.355909e-02, 1.304335e-02, 3.480446e-04, -1.328045e-02, 1.249208e-02, -5.393651e-03, 1.159665e-03, -9.767244e-05),
    7: (0.0, -2.420606e-02, 1.963391e-02, -4.243158e-02, 4.546823e-02, -2.840489e-02, 1.028947e-02, -2.016565e-03, 1.661986e-04, 6.586052e-07),
    8: (-1.097411, 1.459178e-02, -7.910773e-02, 9.353751e-02, -7.349841e-02, 3.824252e-02, -1.328328e-02, 2.971055e-03, -3.876401e-04, 2.208223e-05),
    9: (-0.9217163, 3.740889e-02, -6.681273e-02, 4.53979e-02, -1.973295e-02, 5.601242e-03, -1.00097e-03, 1.04386e-04, -5.429864e-06, 8.963378e-08),
    10: (20.35364, 1.149336e-02, -2.245977e-02, 1.009498e-02, -2.253762e-03, 2.971196e-04, -2.401025e-05, 1.167165e-06, -3.166609e-08, 3.773506e-10),
    11: (0.0, -7.055046e-02, 2.181306e-02, -6.117815e-03, 1.67998e-03, -3.068209e-04, 3.356292e-05, -2.13803e-06, 7.346197e-08, -1.057438e-09),
    12: (-1.015271, -2.728806e-02, 1.745605e-03, -1.081323e-03, 2.474102e-04, -2.463176e-05, 1.268196e-06, -3.393399e-08, 4.090588e-10, -1.299859e-12),
    13: (-11.67016, 3.32128e-02, -1.382082e-02, 2.419262e-03, -2.59246e-04, 1.813305e-05, -8.040351e-07, 2.025658e-08, -2.137944e-10, -1.848109e-13),
    14: (0.0, -6.847429e-02, 2.166918e-02, -3.801549e-03, 4.257443e-04, -3.142447e-05, 1.523771e-06, -4.674747e-08, 8.224522e-10, -6.31424e-12),
    15: (-8.534696, -3.552604e-02, 9.524208e-03, -1.728724e-03, 2.036258e-04, -1.560173e-05, 7.65715e-07, -2.305663e-08, 3.861371e-10, -2.745359e-12),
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
