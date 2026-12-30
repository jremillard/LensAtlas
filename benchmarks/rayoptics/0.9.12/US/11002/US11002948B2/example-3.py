"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19, d21
    1: (0.531915, 3.3044, 0.5797, 0.2609, 0.7009, 0.6602),
    2: (0.683983, 1.6694, 0.3623, 0.582, 1.1534, 0.6319),
    3: (0.90625, 0.1739, 0.3623, 1.3659, 1.3051, 0.6822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4752, 0.000814917, -0.000545622, 0.000550075, 0.0),
    5: (0.0, 0.0039471, 0.00129184, -0.000811532, 0.000244899),
    9: (0.0, -0.0145337, -0.00129436, 0.00210711, 0.0),
    10: (0.0, 0.0184932, -0.00158735, 0.00246402, 0.0),
    19: (0.0, 0.0286579, -0.0148549, 0.0182968, -0.0135381),
}  # fmt: skip


def rows(d7, d8, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (5.4336, 0.2029, 1.7433),  # 1
        (1.3263, 1.2287, None),
        (-4.7042, 0.2754, 1.51742),
        (-3.0199, 0.1159, 1.7433),
        (8.4897, 0.029, None),  # 5
        (4.768, 0.3188, 2.000694),
        (-42.4081, d7, None),
        (0.0, d8, None),
        (1.9341, 0.5072, 1.6935),
        (-6.3173, 0.029, None),  # 10
        (2.5269, 0.4058, 1.497),
        (-4.6473, 0.087, 1.58144),
        (1.3602, 0.3286, None),
        (4.7589, 0.087, 1.7552),
        (1.7894, 0.4638, 1.497),  # 15
        (-2.3687, 0.0, None),
        (0.0, d17, None),
        (-25.6245, 0.087, 1.622625),
        (2.7217, d19, None),
        (4.2815, 0.5797, 1.618),  # 20
        (-4.4512, d21, None),
        (0.0, 0.0681, 1.5168),
        (0.0, 0.1178, None),
        (0.0, 0.1014, 1.5168),
        (0.0, 0.1855, None),  # 25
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
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
