"""Endoscope objective, 7 elements, 1 mm, f/3.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.253165

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3038, 1.883),  # 1
    (0.5711, 0.2248, None),
    (2.9769, 0.322, 1.84666),
    (-1.1896, 0.0608, None),
    (0.0, 0.0608, None),  # 5
    (-1.2284, 0.1823, 1.80518),
    (1.6768, 0.6379, 1.51633),
    (-0.7874, 0.0608, None),
    (5.5207, 0.158, 1.84666),
    (1.7339, 0.8202, 1.51633),  # 10
    (-1.7339, 0.1276, None),
    (0.0, 0.243, 1.51633),
    (0.0, 0.4253, 1.52),
    (0.0, 0.4192, None),
    (2.2345, 0.6987, 1.51603),  # 15
    (19.8755, 0.0425, None),
    (0.0, 0.243, 1.51633),
    (0.0, 0.243, None),
    (0.0, 0.9118, 1.54869),
    (0.0, 0.243, 1.51633),  # 20
    (0.0, -0.152693, None),  # 21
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
lens = build(ROWS, angle=66.549)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
