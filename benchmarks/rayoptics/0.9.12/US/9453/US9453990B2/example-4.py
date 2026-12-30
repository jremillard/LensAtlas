"""Zoom lens, 11 elements, 5.15 to 98 mm, f/3.63 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d21
    1: (1.41873, 0.7, 21.06, 10.15, 3.05),
    2: (5.7115, 18.94, 3.51, 9.39, 13.79),
    3: (13.8614, 29.03, 1.05, 31.4, 1.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.212221, -0.000203046, 3.68336e-06, -2.91033e-07, -1.14353e-09),
    14: (40.1631, 0.000384141, 9.38372e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (36.445, 1.0, 1.90798),  # 1
        (24.37, 2.9, 1.497),
        (110.188, 0.2, None),
        (28.919, 2.3, 1.6968),
        (128.011, d5, None),  # 5
        (-208.104, 0.65, 1.804),
        (6.853, 3.75, None),
        (-16.32, 0.5, 1.6968),
        (52.484, 0.2, None),
        (16.058, 1.25, 1.95906),  # 10
        (53.416, d11, None),
        (0.0, 1.02, None),
        (6.797, 2.2, 1.55332),
        (-28.714, 0.62, None),
        (8.404, 0.7, 1.90798),  # 15
        (5.333, 0.38, None),
        (9.268, 1.4, 1.48749),
        (11.609, d18, None),
        (16.435, 2.2, 1.7725),
        (-20.764, 0.5, 1.84666),  # 20
        (317.434, d21, None),
        (0.0, 0.6, 1.51633),
        (0.0, 1.85, None),  # 23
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=8.37)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.26)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
