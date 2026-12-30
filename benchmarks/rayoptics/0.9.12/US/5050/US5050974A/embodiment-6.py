"""Endoscope objective, 7 elements, 1 mm, f/5.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.185529

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2501, 1.883),  # 1
    (0.7277, 0.2339, None),
    (4.3359, 0.4153, 1.84666),
    (-1.4744, 0.1366, None),
    (0.0, 0.0362, None),  # 5
    (-0.9343, 0.3474, 1.51633),
    (-0.4485, 0.2293, 1.84666),
    (-0.7496, 0.0556, None),
    (9.6712, 0.4725, 1.6583),
    (-1.5915, 0.0556, None),  # 10
    (0.0, 0.3891, 1.52),
    (0.0, 0.3335, 1.51633),
    (0.0, 0.4169, None),
    (-1.007, 0.2628, 1.84666),
    (-1.3897, 0.2501, None),  # 15
    (2.4619, 0.4558, 1.7725),
    (0.0, 0.8338, 1.54814),
    (0.0, 0.2223, 1.51633),
    (0.0, -0.143846, None),  # 19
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
lens = build(ROWS, angle=57.095)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
