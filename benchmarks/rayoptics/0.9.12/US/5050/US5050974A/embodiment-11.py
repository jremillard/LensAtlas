"""Endoscope objective, 7 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2595, 1.883),  # 1
    (0.5514, 0.3444, None),
    (3.168, 0.2595, 1.84666),
    (-3.7801, 0.1038, None),
    (0.0, 0.1557, None),  # 5
    (2.8022, 0.1038, 1.84666),
    (1.1582, 0.4152, 1.51633),
    (-0.9899, 0.0519, None),
    (0.0, 0.3633, 1.51633),
    (0.0, 0.0519, None),  # 10
    (2.999, 0.2595, 1.6583),
    (-1.448, 0.0519, None),
    (0.0, 0.2076, 1.51633),
    (0.0, 0.2617, None),
    (-0.8532, 0.2076, 1.84666),  # 15
    (-19.2311, 0.3281, None),
    (2.6607, 0.4152, 1.7725),
    (-3.2189, 0.2076, None),
    (0.0, 0.7784, 1.54814),
    (0.0, 0.2076, 1.51633),  # 20
    (0.0, -0.124705, None),  # 21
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
lens = build(ROWS, angle=42.56)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
