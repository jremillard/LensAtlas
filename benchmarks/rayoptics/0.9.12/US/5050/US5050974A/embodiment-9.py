"""Endoscope objective, 7 elements, 1 mm, f/4.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.219298

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3083, 1.883),  # 1
    (0.4949, 0.2401, None),
    (-3.9191, 0.4316, 1.76182),
    (-0.8797, 0.0617, None),
    (0.0, 0.2279, None),  # 5
    (3.6532, 0.1233, 1.84666),
    (1.2519, 0.5584, 1.51633),
    (-0.8993, 0.0617, None),
    (0.0, 0.2466, 1.51633),
    (0.0, 0.4316, 1.52),  # 10
    (0.0, 0.1467, None),
    (3.8777, 0.2757, 1.84666),
    (0.9114, 0.9248, 1.51633),
    (-13.0363, 0.2774, None),
    (2.5448, 0.4932, 1.883),  # 15
    (0.0, 0.9248, 1.54814),
    (0.0, 0.2466, 1.51633),
    (0.0, -0.10427, None),  # 18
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
lens = build(ROWS, angle=46.82)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
