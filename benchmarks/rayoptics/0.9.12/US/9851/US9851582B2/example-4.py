"""Zoom lens, 15 elements, 4.12 to 39.89 mm, f/1.65 to 2.32. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d25, d28
    1: (2.49697, 0.98, 16.93, 10.4, 1.46, 3.52),
    2: (6.40376, 10.07, 7.83, 4.35, 5.36, 5.67),
    3: (17.194, 16.14, 1.77, 3.09, 6.9, 5.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.13742, 0.000174386, 1.2808e-06, 1.63173e-16),
    16: (-8.11629, 0.000219279, -1.57913e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (44.098, 1.32, 1.85478),  # 1
        (23.185, 6.42, 1.59522),
        (-638.516, 0.17, None),
        (21.426, 3.63, 1.713),
        (73.924, d5, None),  # 5
        (320.985, 0.6, 1.83481),
        (6.849, 2.76, None),
        (185.189, 0.6, 1.79952),
        (19.814, 1.5, None),
        (-17.064, 0.6, 1.456),  # 10
        (22.499, 0.17, None),
        (15.242, 1.43, 1.95906),
        (60.639, d13, None),
        (0.0, d14, None),
        (7.834, 3.55, 1.75501),  # 15
        (-30.168, 0.72, None),
        (143.347, 0.71, 1.801),
        (6.125, 1.41, None),
        (8.922, 3.37, 1.43875),
        (-9.262, 0.32, None),  # 20
        (-11.77, 0.6, 1.57956),
        (13.937, 2.04, None),
        (13.058, 3.37, 1.48656),
        (-7.349, 0.6, 1.72),
        (-14.52, d25, None),  # 25
        (13.246, 3.35, 1.497),
        (-9.288, 0.6, 1.48749),
        (1687.678, d28, None),
        (0.0, 1.06, 1.51633),
        (0.0, 1.0, None),  # 30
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=35.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
