"""Zoom lens, 9 elements, 4.64 to 52.39 mm, f/3.48 to 6.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d15, d17
    1: (1.33333, 0.4, 11.8494, 4.4878, 3.2558),
    2: (4.63796, 11.1982, 2.0994, 4.9976, 9.6423),
    3: (8.3824, 15.6478, 0.3004, 15.9645, 3.7288),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.38077e-05, -1.27084e-08, 0.0),
    6: (0.0, -0.0014234, 0.000107169, -1.91048e-06),
    7: (0.0, -0.0010982, 0.000141958, -2.83155e-06),
    11: (-1.7203, 0.000527733, 0.0, 0.0),
    12: (0.0, 0.000455539, 0.0, 0.0),
    16: (0.0, -4.64422e-05, 2.29199e-06, 2.77043e-09),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.8948, 0.5, 1.84666),  # 1
        (12.372, 3.3, 1.59252),
        (-243.0567, d3, None),
        (-74.5845, 0.4, 1.883),
        (6.1762, 1.9, None),  # 5
        (-17.7965, 0.6, 1.5311),
        (8.4247, 0.3, None),
        (7.7131, 1.15, 1.94595),
        (17.3242, d9, None),
        (0.0, 0.25, None),  # 10
        (5.3279, 1.7, 1.58913),
        (-11.5395, 0.2, None),
        (3.8789, 1.1, 1.56883),
        (16.5298, 0.3, 2.001),
        (3.3083, d15, None),  # 15
        (9.2913, 1.75, 1.5311),
        (67.0004, d17, None),
        (0.0, 0.21, 1.5168),
        (0.0, 0.39, None),
        (0.0, 0.5, 1.5168),  # 20
        (0.0, 0.6, None),  # 21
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
# From surface 17, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[16:-1])
lens = build(table, epd=epd, angle=42.26)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[16:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[16:-1])
print(json.dumps(out))
