"""Zoom lens, 5 elements, 4.758 to 13.024 mm, f/4.18 to 7.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.13882, 5.808, 0.419, 0.544),
    2: (1.54467, 2.191, 0.752, 3.797),
    3: (1.83437, 0.645, 1.396, 4.691),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000525419, 0.000545142, -6.38339e-05, 4.02065e-05),
    4: (0.0, 0.00364905, 0.000538408, 1.72305e-05, 4.2146e-05),
    6: (0.0, 0.00017793, -0.000762801, -0.000166121, 1.62754e-05),
    7: (0.0, -0.00596458, 0.000427884, -0.000595194, 0.000141564),
    8: (0.0, -0.0215483, 0.00783553, -0.00297686, 0.0006641),
    9: (0.0, -0.0129548, 0.00738953, -0.00214312, 0.000303227),
    10: (0.0, -0.00246107, 0.000126128, -5.69914e-06, 1.99346e-07),
    11: (0.0, -0.00186201, -1.4389e-05, 3.71681e-06, -7.02703e-08),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.2564, 0.8, 1.7725),  # 1
        (3.4235, d2, None),
        (4.214, 1.3261, 1.53048),
        (-9.7728, 1.0064, None),
        (0.0, 0.747, None),  # 5
        (5.2684, 1.1454, 1.53048),
        (-5.2889, d7, None),
        (-5.1285, 0.9414, 1.63219),
        (3.5999, 2.9803, None),
        (6.5443, 2.1837, 1.5834),  # 10
        (52.7254, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=38.545)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
