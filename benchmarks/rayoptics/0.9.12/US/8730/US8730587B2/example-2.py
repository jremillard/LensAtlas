"""Zoom lens, 13 elements, 4.015 to 45.782 mm, f/1.84 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.1878, 0.7, 31.027, 18.78297, 2.23403),
    2: (5.84141, 19.77901, 11.94178, 12.69713, 8.29987),
    3: (16.1739, 29.92741, 1.79959, 6.30809, 14.70891),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00042882, 7.7927e-06, -1.3054e-08),
    9: (0.0, -0.00060362, 8.9092e-06, -3.8039e-08),
    14: (0.0, -9.1865e-05, 1.0809e-07, 0.0),
    15: (0.0, 8.8658e-05, 0.0, 0.0),
    23: (0.0, -0.00049854, 0.0, 0.0),
    24: (0.0, -2.6516e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (64.1556, 1.2, 1.84666),  # 1
        (37.0904, 8.4716, 1.497),
        (-1162.2792, 0.15, None),
        (34.0187, 5.0784, 1.72916),
        (101.4155, d5, None),  # 5
        (297.4979, 1.1, 1.72916),
        (7.7542, 3.4141, None),
        (37.4496, 1.1, 1.53368),
        (18.3906, 2.1481, None),
        (-13.3282, 1.0, 1.59282),  # 10
        (39.537, 2.2, 1.94594),
        (-52.4756, d12, None),
        (0.0, 0.7, None),
        (13.7419, 3.2, 1.53368),
        (-16.6667, 0.2, None),  # 15
        (646.8277, 0.7, 1.84666),
        (21.5938, d17, None),
        (21.0176, 3.4, 1.762),
        (-32.7582, 0.15, None),
        (15.6826, 3.9, 1.56883),  # 20
        (-15.6029, 0.7, 1.80518),
        (15.0481, d22, None),
        (593.473, 2.0, 1.53368),
        (-15.3902, 2.2, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.5213, None),  # 28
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
lens = build(table, epd=epd, angle=38.4)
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
