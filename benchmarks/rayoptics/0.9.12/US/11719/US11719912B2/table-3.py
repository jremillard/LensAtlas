"""Wide-angle lens, 6 elements, 2.65 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 1.07576

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (44.5047, 0.036098, -0.011235, 0.0024402, -0.00036916, 3.6658e-05, -2.1052e-06, 5.2314e-08),
    2: (-1.0974, 0.058864, -0.0014631, -0.0050635, -0.0007147, 0.0022343, -0.0010048, 0.00013568),
    3: (0.9389, -0.025652, -0.0020035, -0.0096416, 0.0093691, -0.0059584, 0.0022326, -0.00031746),
    4: (-80.0, -0.067475, 0.096039, -0.052304, -0.1609, 0.50011, -0.51529, 0.19867),
    6: (-0.9063, -0.072246, 0.24821, -0.65138, 1.5321, -2.2799, 1.9044, -0.66035),
    7: (-10.1837, -0.15088, -0.23377, 1.1682, -2.8058, 4.0951, -3.2218, 1.0865),
    8: (-60.8933, -0.24968, -0.24204, 0.84211, -1.4899, 1.9362, -1.4846, 0.49406),
    9: (-21.8775, 0.00025858, -0.46811, 0.95813, -0.89177, 0.45601, -0.12089, 0.01248),
    10: (-38.0669, 0.098438, -0.50444, 0.92559, -0.88914, 0.48141, -0.13913, 0.016725),
    11: (-0.0189, -0.05537, 0.065028, -0.05847, 0.039358, -0.017526, 0.0044183, -0.00045767),
    12: (-9.9569, -0.053005, -0.057458, 0.034518, -0.0092845, 6.277e-05, 0.00048227, -6.4029e-05),
    13: (-1.9182, -0.10422, 0.033667, -0.0073646, 0.0010629, -9.7257e-05, 5.0883e-06, -1.166e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-92.5717, 0.65, 1.54),  # 1
    (2.128, 1.0873, None),
    (5.3572, 1.3743, 1.65),
    (6.8961, 0.2393, None),
    (0.0, -0.1558, None),  # 5
    (1.8106, 0.9907, 1.55),
    (-5.8997, 0.1124, None),
    (-27.2217, 0.41, 1.67),
    (7.1353, 0.038, None),
    (13.559, 1.1092, 1.55),  # 10
    (-3.327, 0.6301, None),
    (1.9565, 0.6982, 1.54),
    (1.2786, 0.8063, None),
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
