"""Zoom lens, 24 elements, 205 to 389.99 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # entrance pupil diameter, d8, d18, d25
    1: (49.7573, 43.02, 25.57, 38.33),
    2: (94.6578, 78.02, 3.1, 25.8),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (304.97, 8.16, 1.48749),  # 1
        (-999.267, 0.3, None),
        (299.609, 3.55, 1.8061),
        (127.05, 0.11, None),
        (127.907, 12.03, 1.43387),  # 5
        (3844.966, 0.6, None),
        (121.044, 11.08, 1.497),
        (942.757, d8, None),
        (156.356, 6.56, 1.90366),
        (-98.955, 2.3, 1.6968),  # 10
        (80.378, 3.14, None),
        (488.48, 2.1, 1.6968),
        (50.627, 5.43, 1.90366),
        (299.399, 2.12, None),
        (-162.58, 2.0, 1.83481),  # 15
        (89.993, 5.17, None),
        (-74.38, 1.95, 1.83481),
        (1006.217, d18, None),
        (-1013.6, 4.23, 1.497),
        (-100.198, 0.15, None),  # 20
        (162.423, 4.43, 1.497),
        (-274.369, 0.15, None),
        (82.585, 2.2, 1.90366),
        (53.309, 6.69, 1.497),
        (1003.667, d25, None),  # 25
        (-65.984, 2.0, 1.76182),
        (-97.801, 17.75, None),
        (102.573, 5.96, 1.59282),
        (-127.044, 4.25, None),
        (0.0, 22.15, None),  # 30
        (139.42, 3.17, 1.8061),
        (-139.42, 1.55, 1.51633),
        (57.943, 3.27, None),
        (-131.673, 1.5, 1.6516),
        (71.997, 3.68, None),  # 35
        (81.168, 4.07, 1.62299),
        (-120.665, 0.15, None),
        (174.462, 3.04, 1.62299),
        (-122.981, 1.1, None),
        (-65.541, 1.6, 1.8061),  # 40
        (431.47, 45.38, None),
        (67.652, 7.37, 1.57501),
        (-105.478, 2.0, 1.883),
        (435.743, 68.49, None),  # 44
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
lens = build(table, epd=epd, angle=6.02)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
