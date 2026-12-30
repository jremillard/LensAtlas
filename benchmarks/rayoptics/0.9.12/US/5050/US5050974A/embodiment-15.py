"""Endoscope objective, 6 elements, 1 mm, f/6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.147059

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2939, 1.883),  # 1
    (0.5526, 0.2939, None),
    (10.556, 0.2352, 1.84666),
    (-1.355, 0.1451, None),
    (0.0, 0.6146, None),  # 5
    (-2.7945, 0.459, 1.6228),
    (-1.1248, 0.0588, None),
    (10.0688, 0.8628, 1.51633),
    (-0.9345, 0.1293, 1.84666),
    (-2.6316, 0.1047, None),  # 10
    (2.2906, 0.6761, 1.6968),
    (0.0, 0.0176, None),
    (0.0, 0.2352, 1.51633),
    (0.0, 0.0176, None),
    (0.0, 0.6467, 1.52),  # 15
    (0.0, 0.3527, None),
    (0.0, 0.8818, 1.54869),
    (0.0, 0.2352, 1.51633),
    (0.0, -0.159843, None),  # 19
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
lens = build(ROWS, angle=66.501)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
