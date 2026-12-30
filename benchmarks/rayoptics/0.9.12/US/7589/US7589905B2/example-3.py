"""Zoom lens, 14 elements, 14 to 18 mm, f/4.06 to 4.68. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d7, d13, d21, d27
    1: (3.44828, 11.37, 14.84, 2.05, 40.315953),
    2: (3.62812, 8.07, 13.1, 6.83, 40.574942),
    3: (3.84615, 5.16, 10.79, 9.4, 43.224843),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.690968, -9.9343e-06, 1.21449e-08, -9.045e-12, -1.22831e-13),
    27: (0.0, 1.94047e-05, 1.10687e-08, 8.70154e-11, 1.0639e-13),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (49.1129, 3.2, 1.80518),  # 1
        (25.1416, 7.22, None),
        (44.0146, 3.5, 1.58312),
        (15.2219, 8.67, None),
        (76.4343, 7.0, 1.65411),  # 5
        (-41.5098, 1.8, 1.60311),
        (20.614, d7, None),
        (-126.8003, 3.09, 1.72825),
        (-27.6428, 1.57, None),
        (-19.4369, 1.2, 1.60311),  # 10
        (-68.1078, 0.2, None),
        (59.8159, 4.14, 1.51742),
        (-25.5672, d13, None),
        (0.0, 3.98, None),
        (-60.8323, 1.0, 1.8348),  # 15
        (32.9555, 0.2, None),
        (20.4308, 2.6, 1.5927),
        (-88.3811, 0.2, None),
        (24.3987, 1.0, 1.834),
        (12.2001, 6.19, 1.497),  # 20
        (-28.7101, d21, None),
        (-16.6417, 1.2, 1.834),
        (345.6984, 0.15, None),
        (49.8097, 8.19, 1.497),
        (-19.4123, 0.15, None),  # 25
        (-123.5357, 5.0, 1.58312),
        (-29.2968, d27, None),  # 27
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
lens = build(table, epd=epd, angle=57.8)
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
