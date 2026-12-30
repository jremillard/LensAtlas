"""Endoscope objective, 7 elements, 1 mm, f/5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.196078

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2938, 1.883),  # 1
    (0.5752, 0.3779, None),
    (3.6466, 0.4113, 1.76182),
    (-0.6895, 0.1763, 1.60729),
    (-1.7504, 0.0588, None),  # 5
    (0.0, 0.0588, None),
    (-4.2368, 0.2644, 1.72916),
    (-1.217, 0.0588, None),
    (0.0, 0.47, 1.51633),
    (0.0, 0.4113, 1.52),  # 10
    (0.0, 0.0588, None),
    (10.21, 0.2627, 1.84666),
    (1.0151, 0.8813, 1.51633),
    (-2.7301, 0.2563, None),
    (2.4108, 0.47, 1.883),  # 15
    (0.0, 0.9988, None),
    (0.0, 0.235, 1.51633),
    (0.0, -0.462124, None),  # 18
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
lens = build(ROWS, angle=56.79)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
