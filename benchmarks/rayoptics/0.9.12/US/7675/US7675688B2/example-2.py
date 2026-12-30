"""Zoom lens, 8 elements, 4.33 to 17.19 mm, f/2.64 to 6.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d20
    1: (0.432989, 13.5732, 4.4992, 0.523917),
    2: (0.859985, 4.8966, 9.5387, 0.523638),
    3: (1.71901, 0.5, 19.6767, 0.522558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8383, 0.0003718, 8.8555e-06, -1.1321e-07, 4.4606e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
    13: (1.0956, 0.00096783, 0.00011876, 0.0, 0.0),
    14: (133.0788, 0.0020102, 0.00022415, -3.0406e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.1083, 1.0, 1.8208),  # 1
        (4.7853, 4.1, None),
        (-49.9918, 0.7, 1.48749),
        (24.8321, 0.1, None),
        (12.2474, 1.65, 1.84666),  # 5
        (40.4933, d6, None),
        (5.7928, 1.5, 1.80139),
        (51.9966, 0.5, None),
        (0.0, -0.4, None),
        (6.0016, 1.8, 1.71999),  # 10
        (89.1648, 0.4, 2.0033),
        (3.3191, 0.37, None),
        (4.702, 1.7, 1.49782),
        (26.1703, d14, None),
        (14.7916, 1.85, 1.49782),  # 15
        (-27.0686, 1.1894, None),
        (0.0, 0.25, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, d20, None),  # 20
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
lens = build(table, epd=epd, angle=43.86)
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
