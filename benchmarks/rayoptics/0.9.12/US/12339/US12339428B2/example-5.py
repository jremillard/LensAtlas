"""Zoom lens, 19 elements, 24.72 to 194 mm, f/4.12 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d27, d30, d34
    1: (6.0, 1.5, 18.36307, 13.02129, 6.45265, 9.82549, 9.291396),
    2: (8.92857, 16.60455, 10.1501, 4.83611, 6.2892, 18.17413, 17.443712),
    3: (17.7419, 37.99399, 3.58234, 1.75831, 8.47335, 19.06777, 28.355848),
    4: (29.8461, 53.23975, 1.6659, 1.47831, 2.5, 25.32113, 40.1916),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4.7341, 1.16802e-06, 2.03518e-09, 1.81447e-11, 8.58869e-14),
    13: (2.2914, -1.11111e-06, 1.49282e-09, -3.7211e-11, 6.45032e-13),
    15: (-0.9723, -8.27654e-06, 1.77158e-08, -1.81439e-10, 1.08193e-12),
    27: (0.9922, 1.24262e-05, -1.46784e-08, 3.73707e-10, -2.02655e-12),
    30: (0.9072, -8.91746e-06, 3.6518e-08, -5.04265e-10, 1.78607e-12),
}  # fmt: skip


def rows(d5, d13, d19, d27, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (120.0314, 2.0, 1.84666),  # 1
        (75.2829, 6.2421, 1.49782),
        (-2364.7242, 0.1, None),
        (64.4734, 5.0111, 1.607834),
        (308.6603, d5, None),  # 5
        (221.2774, 1.25, 1.883),
        (17.163, 5.2789, None),
        (-38.7201, 1.1, 1.903162),
        (95.9763, 0.1, None),
        (40.106, 4.3656, 1.92286),  # 10
        (-33.5026, 0.9492, None),
        (-22.3899, 1.1, 1.882762),
        (-102.6938, d13, None),
        (0.0, 0.8341, None),
        (31.3299, 2.7567, 1.517039),  # 15
        (394.2979, 1.0, None),
        (76.969, 1.1, 1.906571),
        (30.3656, 2.9449, 1.623046),
        (-89.6818, d19, None),
        (23.7528, 3.8095, 1.659437),  # 20
        (83.0826, 2.6863, None),
        (52.1032, 1.8385, 1.95462),
        (15.4393, 5.4045, 1.48749),
        (-39.4485, 0.1, None),
        (37.0327, 3.3978, 1.593103),  # 25
        (-838.1647, 1.25, 1.810385),
        (82.5521, d27, None),
        (623.8813, 3.1385, 1.80809),
        (-33.6869, 1.0, 1.836497),
        (32.8807, d30, None),  # 30
        (-21.3174, 1.25, 1.663819),
        (-31.8044, 0.1043, None),
        (92.9303, 3.5471, 1.727721),
        (-394.154, d34, None),  # 34
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.6115)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
