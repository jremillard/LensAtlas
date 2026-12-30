"""Endoscope objective, 11 elements, 1.084 mm, f/3.42, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d12, d15
    1: (0.108401, 0.15, 0.3435, 0.5685),
    2: (0.117611, 0.57, 0.256, 0.236),
}


def rows(d9, d12, d15):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.34, 1.88815),  # 1
        (1.3383, 1.078, None),
        (6.044, 0.45, 1.48915),
        (2.0791, 0.843, None),
        (14.182, 1.6, 1.77621),  # 5
        (-1.6879, 0.32, 1.58482),
        (-4.5957, 0.02, None),
        (4.0754, 0.717, 1.59667),
        (-8.6881, d9, None),
        (-19.9927, 0.4, 1.85504),  # 10
        (6.0323, 0.2, None),
        (0.0, d12, None),
        (7.0194, 0.3, 1.64268),
        (1.2018, 0.65, 1.49846),
        (4.6383, d15, None),  # 15
        (3.0725, 0.8, 1.77621),
        (-6.843, 0.241, None),
        (10.9631, 1.5, 1.53947),
        (-2.0587, 0.35, 1.97189),
        (-5.006, 0.116, None),  # 20
        (0.0, 0.5, 1.51825),
        (0.0, 0.8, None),
        (0.0, 0.55, 1.88815),  # 23
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=65.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
