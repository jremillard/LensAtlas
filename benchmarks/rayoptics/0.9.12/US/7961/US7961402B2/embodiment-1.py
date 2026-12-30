"""Zoom lens, 20 elements, 25.7 to 340 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d22, d29, d35
    1: (7.34286, 2.1, 32.218, 2.239, 7.676, 2.795, 41.163918),
    2: (20.4082, 50.788, 12.069, 5.569, 4.345, 6.716, 57.392402),
    3: (58.6207, 83.781, 2.0, 7.834, 2.081, 1.68, 72.500391),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (191.245, 2.8, 1.834),  # 1
        (73.266, 10.188, 1.43875),
        (-395.356, 0.15, None),
        (70.272, 8.5, 1.58913),
        (602.678, d5, None),  # 5
        (36.64, 1.3, 1.834),
        (20.782, 5.646, None),
        (213.262, 1.3, 1.8061),
        (16.561, 6.137, 1.78472),
        (65.171, 5.258, None),  # 10
        (-25.036, 1.1, 1.7725),
        (47.441, 2.787, 1.80518),
        (-99.062, d13, None),
        (0.0, 1.0, None),
        (31.169, 3.348, 1.62299),  # 15
        (-100.241, 0.1, None),
        (45.7, 3.942, 1.48749),
        (-30.485, 1.1, 1.80518),
        (-121.511, d19, None),
        (-33.827, 1.2, 1.7432),  # 20
        (21.75, 2.522, 1.80518),
        (56.053, d22, None),
        (145.032, 4.243, 1.48749),
        (-23.598, 0.1, None),
        (66.781, 2.977, 1.618),  # 25
        (-87.412, 0.1, None),
        (27.342, 5.486, 1.497),
        (-25.521, 1.2, 1.801),
        (138.304, d29, None),
        (-130.507, 1.2, 1.805),  # 30
        (34.173, 1.606, None),
        (-148.058, 1.2, 1.7725),
        (31.301, 0.1, None),
        (28.304, 3.52, 1.74077),
        (-71.573, d35, None),  # 35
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
lens = build(table, epd=epd, angle=30.3)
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
