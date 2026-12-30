"""Zoom lens, 19 elements, 102.79 to 389.03 mm, f/4.63 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d15, d16, d19, d26, d34
    1: (22.2009, 4.0, 30.8, 1.6, 8.54, 22.58, 12.3, 64.93),
    2: (39.2868, 55.51, 23.46, 3.74, 21.82, 14.5, 7.79, 69.44),
    3: (66.3874, 76.0, 1.18, 17.22, 37.7, 7.42, 1.2, 76.02),
}


def rows(d5, d10, d15, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (124.836, 7.2, 1.48749),  # 1
        (1676.693, 0.98, None),
        (120.004, 3.5, 1.65412),
        (61.568, 10.94, 1.497),
        (544.957, d5, None),  # 5
        (431.883, 1.6, 1.7725),
        (60.657, 4.14, None),
        (-69.337, 1.6, 1.6968),
        (69.337, 3.45, 1.84666),
        (-39825.716, d10, None),  # 10
        (144.059, 5.43, 1.43387),
        (-58.691, 0.15, None),
        (86.387, 5.4, 1.51742),
        (-63.789, 1.6, 2.001),
        (-230.312, d15, None),  # 15
        (0.0, d16, None),
        (-48.183, 1.4, 1.60342),
        (48.183, 3.96, 1.78472),
        (-272.606, d19, None),
        (-190.803, 2.96, 1.7725),  # 20
        (-54.451, 0.15, None),
        (55.678, 5.76, 1.48749),
        (-46.398, 1.4, 1.84666),
        (-285.08, 0.15, None),
        (56.546, 2.91, 1.6968),  # 25
        (227.154, d26, None),
        (85.447, 1.1, 1.7725),
        (24.359, 3.47, None),
        (-78.06, 2.46, 1.80518),
        (-33.722, 1.28, None),  # 30
        (-32.129, 1.1, 1.7725),
        (94.043, 6.5, None),
        (56.876, 4.39, 1.6134),
        (-131.603, d34, None),  # 34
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
lens = build(table, epd=epd, angle=11.89)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=6.17)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.18)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
