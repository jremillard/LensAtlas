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
    1: (3.44828, 11.87, 15.33, 2.01, 40.309566),
    2: (3.62812, 8.6, 13.58, 7.11, 40.231981),
    3: (3.84615, 5.65, 11.26, 9.87, 42.737241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.721435, -7.44819e-06, 5.03521e-09, 2.13935e-11, -1.27243e-13),
    27: (0.0, 1.84594e-05, 1.28856e-08, 6.33452e-11, 1.20449e-13),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (55.3327, 3.2, 1.80518),  # 1
        (27.0408, 5.4, None),
        (40.9874, 3.5, 1.58313),
        (15.6816, 9.23, None),
        (98.3656, 7.0, 1.65412),  # 5
        (-39.4491, 1.8, 1.60311),
        (20.2006, d7, None),
        (-107.31, 3.05, 1.72825),
        (-27.3445, 1.14, None),
        (-19.6593, 1.2, 1.60311),  # 10
        (-56.9082, 0.2, None),
        (63.4597, 4.2, 1.51742),
        (-26.5055, d13, None),
        (0.0, 4.16, None),
        (-51.7739, 1.0, 1.83481),  # 15
        (34.0735, 0.2, None),
        (21.075, 2.69, 1.5927),
        (-71.2566, 0.2, None),
        (25.0467, 1.0, 1.834),
        (12.3888, 6.43, 1.497),  # 20
        (-27.1084, d21, None),
        (-16.7857, 1.2, 1.834),
        (416.0442, 0.15, None),
        (51.7229, 8.4, 1.497),
        (-19.4338, 0.15, None),  # 25
        (-125.9912, 5.0, 1.58313),
        (-29.9698, d27, None),  # 27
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
