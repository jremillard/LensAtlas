"""Endoscope objective, 7 elements, 1 mm, f/3.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.253807

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3045, 1.883),  # 1
    (0.5725, 0.2253, None),
    (2.9842, 0.3228, 1.84666),
    (-1.1924, 0.0609, None),
    (0.0, 0.0609, None),  # 5
    (-1.2314, 0.1827, 1.80518),
    (1.6809, 0.6395, 1.51633),
    (-0.7893, 0.0609, None),
    (5.5341, 0.1583, 1.84666),
    (1.7381, 0.8222, 1.51633),  # 10
    (-1.7381, 0.1279, None),
    (0.0, 0.9135, 1.52),
    (0.0, 0.2436, None),
    (2.24, 0.7004, 1.51633),
    (19.9239, 0.3045, None),  # 15
    (0.0, 1.1389, 1.54869),
    (0.0, 0.2436, 1.51633),
    (0.0, -0.148622, None),  # 18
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
lens = build(ROWS, angle=66.849)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
