"""Endoscope objective, 3 elements, 1.103 mm, f/4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.222828

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.883),  # 1
    (1.3595, 0.543, None),
    (0.0, 4.688, 1.883),
    (0.0, 0.15, None),
    (0.0, 0.2, None),  # 5
    (-12.1267, 0.4947, 1.883),
    (-2.618, 0.1735, None),
    (0.0, 0.4, 1.52287),
    (0.0, 0.1, None),
    (-12.2163, 0.5211, 1.883),  # 10
    (-3.3203, 0.15, None),
    (0.0, 0.62, 1.514),
    (0.0, 0.03, None),
    (0.0, 0.4, 1.52287),
    (0.0, 2.0182, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 0.5, 1.51633),
    (0.0, 0.0554089, None),  # 18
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
lens = build(ROWS, angle=59.85)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
