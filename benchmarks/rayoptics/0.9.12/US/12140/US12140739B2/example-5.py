"""Zoom lens, 19 elements, 24.8 to 67.9 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d26, d30, d32, d34, d36
    1: (8.49315, 2.0, 18.835, 9.48, 2.777, 6.407, 3.039, 2.329, 11.379631),
    2: (17.1233, 20.708, 5.825, 3.315, 2.126, 6.601, 10.144, 2.594, 23.627801),
    3: (23.2534, 31.055, 2.0, 2.0, 2.0, 5.787, 13.339, 2.721, 31.345448),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.8986e-06, -1.09792e-09, 1.24848e-12, 1.65714e-15),
    20: (0.0, -1.21758e-05, 2.33795e-10, 1.34229e-11, -2.74633e-14),
    26: (0.0, 2.89243e-06, -6.52485e-09, 1.47471e-14, 1.05852e-14),
    31: (0.0, -5.73632e-06, -2.30482e-08, 6.15426e-11, -2.77958e-13),
}  # fmt: skip


def rows(d5, d13, d19, d26, d30, d32, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (11891.683, 2.5, 1.84666),  # 1
        (259.8551, 3.953, 1.59319),
        (4532.4082, 0.2, None),
        (82.2793, 6.511, 1.816),
        (637.532, d5, None),  # 5
        (166.9549, 2.0, 1.67798),
        (18.9915, 7.826, None),
        (-128.0661, 1.2, 1.59319),
        (39.3297, 0.2, None),
        (30.2329, 3.805, 1.85),  # 10
        (108.1671, 4.249, None),
        (-26.731, 1.2, 1.603),
        (-50.119, d13, None),
        (0.0, 1.5, None),
        (52.2117, 3.906, 1.90265),  # 15
        (-426.9813, 0.2, None),
        (36.5119, 7.383, 1.49782),
        (-31.0542, 1.3, 1.816),
        (191.2416, d19, None),
        (83.3066, 4.681, 1.82098),  # 20
        (-38.9988, 0.299, None),
        (-52.7599, 1.2, 1.85478),
        (26.2315, 6.594, 1.49782),
        (-62.947, 0.212, None),
        (52.3086, 5.49, 1.80604),  # 25
        (-58.3708, d26, None),
        (592.1811, 3.338, 1.94594),
        (-62.8662, 0.2, None),
        (-106.807, 1.2, 1.7725),
        (28.0432, d30, None),  # 30
        (-84.0436, 1.3, 1.9515),
        (101.0812, d32, None),
        (76.798, 4.332, 1.83481),
        (-571.5236, d34, None),
        (-84.4248, 2.428, 1.67252),  # 35
        (-64.1857, d36, None),  # 36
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
lens = build(table, epd=epd, angle=42.59)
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
print(json.dumps(out))
