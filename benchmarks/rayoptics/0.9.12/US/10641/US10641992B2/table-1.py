"""Miniature camera lens, 7 elements, 4.204 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.37296

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1078, 0.0063063, 0.011402, -0.0083356, 0.0056202, 0.0011671, -0.0022435, 0.00098555),
    3: (-246.0383, -0.024676, 0.043406, -0.01281, -0.0077013, 0.0033199, 0.0035587, -0.0017611),
    4: (-33.1179, -0.026121, 0.026747, 0.01004, -0.01868, -0.001082, 0.011167, -0.0049503),
    5: (-10.3084, 0.017493, 0.022866, 0.0047757, -0.0073084, 0.0028145, 0.0014199, 0.00081685),
    6: (-228.9197, -0.0046764, -0.051409, -0.0041808, 0.020405, -0.0068281, -0.024644, 0.015112),
    7: (-214.4519, -0.081029, -0.027488, 0.0071542, -0.0025832, -0.00156, 0.00063675, 0.00016097),
    8: (-73.2785, -0.094913, -0.0088859, 0.0046845, 0.0045908, 0.0010955, -0.0003447, -0.00054633),
    9: (-115.4739, -0.073602, -0.0060568, 0.0041035, 0.0014956, -9.3694e-05, -0.00011519, -6.244e-05),
    10: (-4.3814, -0.040309, -0.028499, -0.0039709, 0.0059779, 0.0016723, -0.00039771, -0.000124),
    11: (-2.2628, -0.045639, -0.00080644, -0.0015164, 0.00095187, 0.00049905, 9.2572e-05, -5.5701e-05),
    12: (229.8218, -0.047424, 0.010506, 7.9537e-05, -0.0013655, 0.00010804, 2.3326e-05, 1.3278e-06),
    13: (-71.4056, -0.00090897, -0.0045644, 0.0002042, 4.9429e-05, 2.6967e-06, -1.0234e-07, -7.5576e-08),
    14: (5.0157, -0.014736, 0.0033678, 1.2506e-05, -1.8037e-05, -4.0277e-07, 7.0534e-08, 2.0538e-09),
    15: (-8.7881, -0.033506, 0.0049808, -0.00055969, 2.5486e-05, 6.3059e-07, -1.1893e-08, -5.2663e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.888, 0.439, 1.5441),  # 1
    (0.0, 0.158, 1.5441),  # 2: stop
    (5.873, 0.081, None),
    (2.788, 0.256, 1.7727),
    (2.165, 0.524, None),  # 5
    (-85.068, 0.361, 1.5441),
    (18.652, 0.03, None),
    (4.735, 0.3, 1.8012),
    (6.787, 0.321, None),
    (-7.08, 0.852, 1.5352),  # 10
    (-1.307, 0.032, None),
    (-30.663, 0.398, 1.5855),
    (13.027, 0.455, None),
    (-7.821, 0.349, 1.5352),
    (2.001, 0.5, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.242, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=39.485)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
