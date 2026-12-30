"""Zoom lens, 13 elements, 21 to 35 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d26
    1: (7.5, 1.5, 21.372, 36.94233),
    2: (9.67857, 5.349, 9.396, 45.054832),
    3: (12.5, 1.5, 4.782, 53.540206),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (97.1844, 3.8, 1.883),  # 1
        (215.7766, 0.1, None),
        (50.2047, 1.7, 1.7865),
        (19.6623, 7.1994, None),
        (46.4736, 1.7, 1.863),  # 5
        (24.6785, 2.4561, None),
        (23.217, 3.2571, 1.56907),
        (36.6405, d8, None),
        (61.9348, 1.7, 1.6968),
        (23.0302, 3.3336, None),  # 10
        (428.9358, 1.7, 1.755),
        (58.7548, 1.93, None),
        (32.0759, 4.9938, 1.74),
        (156.5435, d14, None),
        (0.0, 1.0, None),  # 15
        (106.1486, 3.1855, 1.6583),
        (-62.7322, 0.1, None),
        (22.7957, 8.1769, 1.58313),
        (-137.6814, 1.8502, None),
        (-52.9895, 8.3404, 1.874),  # 20
        (25.4751, 1.8087, None),
        (113.135, 3.4055, 1.603),
        (-31.0102, 0.1, None),
        (434.7946, 4.974, 1.60311),
        (-17.9517, 1.2, 1.834),  # 25
        (-38.1831, d26, None),  # 26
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
lens = build(table, epd=epd, angle=46.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
