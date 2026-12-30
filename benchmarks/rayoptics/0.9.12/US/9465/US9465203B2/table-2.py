"""Zoom lens, 21 elements, 102.79 to 389.03 mm, f/4.63 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # entrance pupil diameter, d6, d14, d19, d20, d23, d30, d38
    1: (22.2009, 1.5, 37.75, 1.61, 11.62, 16.52, 9.98, 67.26),
    2: (40.4798, 53.0, 24.29, 11.57, 22.7, 8.94, 6.91, 70.32),
    3: (66.5009, 78.5, 1.4, 26.37, 35.24, 4.5, 1.35, 75.88),
}


def rows(d6, d14, d19, d20, d23, d30, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (109.67, 6.94, 1.62299),  # 1
        (495.105, 0.15, None),
        (147.45, 2.7, 1.65412),
        (64.698, 0.11, None),
        (65.113, 10.78, 1.43875),  # 5
        (1037.902, d6, None),
        (111.494, 4.03, 1.59551),
        (-147.429, 1.7, 1.7725),
        (132.617, 2.22, None),
        (223.886, 1.55, 1.7725),  # 10
        (63.492, 4.14, None),
        (-63.227, 1.55, 1.60311),
        (80.909, 3.0, 1.84666),
        (689.532, d14, None),
        (132.772, 5.44, 1.43387),  # 15
        (-62.875, 0.18, None),
        (87.368, 5.37, 1.51742),
        (-66.028, 1.6, 1.90366),
        (-375.161, d19, None),
        (0.0, d20, None),  # 20
        (-48.828, 1.4, 1.5927),
        (48.828, 3.87, 1.78472),
        (-249.921, d23, None),
        (-192.509, 2.72, 1.762),
        (-53.844, 0.16, None),  # 25
        (57.166, 5.64, 1.48749),
        (-44.894, 1.4, 1.84666),
        (-452.162, 0.15, None),
        (52.725, 2.93, 1.72916),
        (215.772, d30, None),  # 30
        (55.796, 1.2, 1.883),
        (23.347, 4.08, None),
        (-65.479, 2.53, 1.80518),
        (-32.044, 1.33, None),
        (-29.925, 1.2, 1.72916),  # 35
        (99.181, 4.3, None),
        (51.642, 4.11, 1.65412),
        (-235.796, d38, None),  # 38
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
