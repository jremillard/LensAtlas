"""Wide-angle lens, 6 elements, 2.82 mm, f/2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.09525

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (44.5047, 0.027028, -0.0063171, 0.0012887, -0.00020923, 2.2748e-05, -1.3927e-06, 3.594e-08),
    2: (-0.9831, 0.044855, -0.0021489, 0.010154, -0.013807, 0.0097349, -0.0034894, 0.00045183),
    3: (-53.5899, -0.028257, -0.012789, 0.010141, -0.010258, 0.0038319, 0.00020943, -0.00020485),
    4: (-80.0, -0.061988, 0.0030921, 0.14888, -0.37361, 0.50683, -0.35253, 0.10259),
    6: (-0.5871, -0.0251, 0.048202, -0.049794, 0.18544, -0.32739, 0.29504, -0.096979),
    7: (-22.3617, -0.18568, 0.0069733, 0.29752, -0.62949, 0.86803, -0.68477, 0.25122),
    8: (-60.8933, -0.29173, -0.032332, 0.28483, -0.025299, -0.43775, 0.4552, -0.1416),
    9: (-21.8775, -0.081832, -0.18566, 0.63197, -0.75369, 0.47624, -0.15743, 0.02136),
    10: (-38.0669, 0.029123, -0.23822, 0.49138, -0.52831, 0.31484, -0.098496, 0.012741),
    11: (0.396, -0.031771, 0.034783, -0.042394, 0.032705, -0.016137, 0.0044186, -0.0004617),
    12: (-25.3712, -0.11314, -0.050513, 0.076884, -0.046459, 0.015063, -0.0024284, 0.00015286),
    13: (-2.6968, -0.13597, 0.063418, -0.020913, 0.0045225, -0.00062768, 4.9612e-05, -1.6677e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-24.7369, 0.65, 1.54),  # 1
    (2.3664, 1.0579, None),
    (8.9194, 1.3071, 1.65),
    (-35.4706, 0.3357, None),
    (0.0, -0.1075, None),  # 5
    (2.1938, 0.8525, 1.55),
    (-6.1662, 0.1789, None),
    (-18.2251, 0.41, 1.67),
    (3.896, 0.051, None),
    (4.194, 1.1313, 1.55),  # 10
    (-3.1687, 0.9058, None),
    (3.1238, 0.5872, 1.54),
    (1.3462, 0.6301, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 15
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
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
