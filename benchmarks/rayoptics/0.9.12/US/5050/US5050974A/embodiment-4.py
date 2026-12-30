"""Endoscope objective, 6 elements, 1 mm, f/4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.200803

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2801, 1.883),  # 1
    (0.612, 0.3221, None),
    (22.2335, 0.3269, 1.76182),
    (-1.1753, 0.1947, None),
    (0.0, 0.288, None),  # 5
    (-2.6427, 0.2739, 1.72916),
    (-1.0365, 0.0884, None),
    (0.0, 0.8403, 1.52),
    (0.0, 0.112, None),
    (2.7229, 0.7899, 1.51633),  # 10
    (-0.9884, 0.2196, 1.84666),
    (-4.9509, 0.2522, None),
    (2.4923, 0.4482, 1.883),
    (0.0, 0.8403, 1.54814),
    (0.0, 0.2241, 1.51633),  # 15
    (0.0, -0.11356, None),  # 16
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
lens = build(ROWS, angle=56.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
