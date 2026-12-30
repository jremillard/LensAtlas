"""Endoscope objective, 6 elements, 1 mm, f/3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.321543

ROWS = [  # radius (0 is flat), thickness, index
    (5.7266, 0.3579, 1.883),  # 1
    (0.8615, 1.6801, None),
    (1.7123, 0.8102, 1.713),
    (-3.5156, 0.0039, None),
    (0.0, 0.0659, None),  # 5
    (2.4711, 0.6563, 1.51633),
    (-0.7133, 0.2863, 1.80518),
    (-1.2246, 0.0636, None),
    (0.0, 0.1034, 1.53172),
    (0.0, 0.172, None),  # 10
    (-0.962, 0.2147, 1.72825),
    (-2.5078, 0.0517, None),
    (7.1019, 0.5011, 1.51633),
    (-19.3899, 0.7158, None),
    (0.0, 0.3579, 1.51633),  # 15
    (0.0, -0.10974, None),  # 16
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
lens = build(ROWS, angle=69.135)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
