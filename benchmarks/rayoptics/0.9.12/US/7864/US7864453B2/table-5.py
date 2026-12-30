"""Zoom lens, 21 elements, 70 to 210 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d12, d15
    1: (16.9903, 2.0, 43.2, 12.19),
    2: (25.4854, 23.39, 32.5, 1.5),
    3: (50.9709, 44.7, 0.5, 12.19),
}


def rows(d5, d12, d15):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (157.405, 2.5, 1.84666),  # 1
        (97.124, 9.09, 1.497),
        (-412.287, 0.15, None),
        (75.503, 8.11, 1.48749),
        (790.066, d5, None),  # 5
        (526.172, 2.0, 1.883),
        (50.309, 5.36, None),
        (-85.443, 1.5, 1.883),
        (69.148, 4.03, 1.92286),
        (-162.029, 1.79, None),  # 10
        (-51.57, 1.5, 1.883),
        (-81.999, d12, None),
        (73.186, 1.5, 1.8061),
        (34.778, 5.81, 1.62299),
        (-183.955, d15, None),  # 15
        (0.0, 1.0, None),
        (54.358, 3.25, 1.7725),
        (118.994, 0.15, None),
        (22.857, 5.06, 1.57099),
        (43.696, 2.33, None),  # 20
        (22.586, 1.5, 1.84666),
        (15.362, 0.68, 1.63555),
        (16.305, 13.7, None),
        (30.872, 5.74, 1.48749),
        (-39.183, 1.7, 1.8061),  # 25
        (-121.0, 3.0, None),
        (65.604, 1.5, 1.834),
        (21.392, 4.52, None),
        (-20.577, 1.5, 1.7725),
        (152.481, 0.15, None),  # 30
        (94.197, 4.21, 1.48749),
        (-45.861, 1.29, 1.63555),
        (-27.903, 6.8, None),
        (67.926, 0.5, 1.62524),
        (37.881, 7.65, 1.62588),  # 35
        (-103.043, 43.05, None),  # 36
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.64)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
