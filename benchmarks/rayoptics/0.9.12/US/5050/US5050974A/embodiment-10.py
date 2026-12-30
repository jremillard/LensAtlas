"""Endoscope objective, 8 elements, 1 mm, f/4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.204918

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2488, 1.883),  # 1
    (0.7435, 0.5417, None),
    (1.3809, 0.2764, 1.84666),
    (-1.3809, 0.0276, None),
    (0.0, 0.0829, None),  # 5
    (-0.8646, 0.1382, 1.84666),
    (0.8646, 0.4809, 1.51633),
    (-0.8646, 0.0553, None),
    (47.8043, 0.4146, 1.6968),
    (-1.2394, 0.0553, None),  # 10
    (0.0, 0.8292, 1.52),
    (0.0, 0.2266, None),
    (-1.5777, 0.1658, 1.84666),
    (-5.2858, 0.3206, 1.51633),
    (-2.7855, 0.2545, None),  # 15
    (2.3306, 0.4699, 1.7725),
    (0.0, 0.8292, 1.54814),
    (0.0, 0.2211, 1.51633),
    (0.0, -0.123074, None),  # 19
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=57.535)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
