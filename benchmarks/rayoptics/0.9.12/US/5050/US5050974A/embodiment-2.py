"""Endoscope objective, 7 elements, 1 mm, f/4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.207469

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2987, 1.883),  # 1
    (0.492, 0.221, None),
    (30.2837, 0.2747, 1.84666),
    (-1.1561, 0.0597, None),
    (0.0, 0.1016, None),  # 5
    (-4.1194, 0.1792, 1.80518),
    (2.147, 0.4779, 1.51633),
    (-0.7172, 0.1135, None),
    (-46.569, 0.1553, 1.84666),
    (1.264, 0.7168, 1.51633),  # 10
    (-1.7141, 0.1254, None),
    (0.0, 0.2389, 1.51633),
    (0.0, 0.4182, 1.52),
    (0.0, 0.2389, 1.51633),
    (0.0, 0.0896, None),  # 15
    (2.3145, 0.7168, 1.53172),
    (-8.4075, 0.6094, None),
    (0.0, 1.1171, 1.54869),
    (0.0, 0.2389, 1.51633),
    (0.0, -0.157817, None),  # 20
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
lens = build(ROWS, angle=66.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
