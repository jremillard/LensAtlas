"""Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.62 to 6.6. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d20
    1: (4.55249, 24.44, 5.3, 3.74, 9.545046),
    2: (6.51769, 6.57, 10.52, 12.01, 9.526397),
    3: (7.34848, 2.05, 13.64, 17.71, 9.543511),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.01514e-05, 7.60272e-08, -8.33546e-10, 1.57294e-12),
    6: (0.0, -1.19935e-05, -7.39414e-08, 1.06814e-09, -8.74368e-12),
    13: (0.0, -9.48763e-05, -1.20944e-07, -3.50716e-08, 7.10609e-10),
    15: (0.0, -0.000133067, 2.79113e-06, -1.66578e-08, -3.03507e-11),
    16: (0.0, -9.59859e-05, 2.68605e-06, -2.60631e-08, 8.2491e-11),
}  # fmt: skip


def rows(d5, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (415.8197, 1.2, 1.83481),  # 1
        (13.9397, 0.2, 1.56093),
        (12.2524, 5.76, None),
        (23.3129, 2.5, 1.92286),
        (45.37, d5, None),  # 5
        (14.1993, 1.0, 1.83441),
        (8.4743, 3.3, 1.755),
        (69.9056, 1.5, None),
        (0.0, 2.3, None),
        (12.4272, 0.7, 1.953747),  # 10
        (8.3425, 4.1, 1.496997),
        (-66.3702, 1.2, None),
        (25.4896, 0.9, 1.801387),
        (13.6978, d14, None),
        (-29.0995, 1.0, 1.801387),  # 15
        (117.1841, d16, None),
        (-116.7933, 3.27, 1.953747),
        (-36.3587, 0.5, None),
        (971.6152, 2.0, 1.953747),
        (-167.5953, d20, None),  # 20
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
lens = build(table, epd=epd, angle=42.985)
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
