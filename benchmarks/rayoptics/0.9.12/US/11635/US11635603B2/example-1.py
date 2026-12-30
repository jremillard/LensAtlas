"""Zoom lens, 17 elements, 18.5 to 137.1 mm, f/3.6 to 5.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d12, d14, d24, d29
    1: (5.13889, 1.5, 2.8, 24.136, 9.609, 38.014014),
    2: (12.7372, 26.47, 4.647, 7.594, 5.561, 75.064253),
    3: (23.1588, 40.393, 7.254, 3.0, 5.0, 82.969659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (21.2541, 2.37311e-06, -3.87675e-09, -4.25245e-11, 9.37969e-14),
    13: (-1.1061, 9.88612e-07, -4.78288e-08, 1.14604e-09, -6.39255e-12),
    22: (-0.4236, 4.90141e-06, 6.98139e-08, -4.01292e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (211.4444, 2.0, 1.84666),  # 1
        (65.7391, 8.1, 1.59319),
        (-279.8993, 0.1, None),
        (52.3714, 5.642, 1.816),
        (145.444, d5, None),  # 5
        (200.0, 0.15, 1.55389),
        (209.8495, 1.2, 1.772499),
        (13.145, 7.067, None),
        (-44.1409, 1.0, 1.882997),
        (73.499, 0.972, None),  # 10
        (33.3323, 5.131, 1.84666),
        (-33.7584, d12, None),
        (-30.5788, 1.0, 1.816),
        (91.7167, d14, None),
        (0.0, 0.4, None),  # 15
        (23.1362, 1.0, 1.90265),
        (16.083, 4.4, 1.528284),
        (-34.2215, 0.1, None),
        (21.5394, 4.256, 1.49782),
        (-30.0815, 1.0, 1.90366),  # 20
        (-404.9013, 2.791, None),
        (-56.4055, 1.0, 1.729157),
        (14.6457, 2.576, 1.85026),
        (30.4317, d24, None),
        (306.4339, 3.55, 1.48749),  # 25
        (-29.9125, 0.1, None),
        (62.6797, 7.421, 1.48749),
        (-15.5, 1.301, 1.882997),
        (-34.7471, d29, None),  # 29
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
lens = build(table, epd=epd, angle=39.05)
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
