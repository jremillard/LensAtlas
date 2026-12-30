"""Endoscope objective, 6 elements, 1.028 mm, f/6.178, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d4, d6
    1: (0.102762, 0.16, 0.7),
    2: (0.102884, 0.49, 0.37),
}


def rows(d4, d6):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (0.8359, 0.55, None),
        (-2.339, 0.42, 1.883),
        (-5.702, d4, None),
        (1.354, 0.46, 1.58913),  # 5
        (1.581, d6, None),
        (0.0, 0.03, None),
        (0.0, 0.15, None),
        (2.8343, 1.15, 1.7725),
        (-3.2936, 1.35, None),  # 10
        (2.439, 1.1, 1.48749),
        (-1.322, 0.52, 1.95906),
        (-3.071, 0.09, None),
        (0.0, 0.8, 1.521),
        (0.0, 0.7435, None),  # 15
        (0.0, 0.7, 1.51633),
        (0.0, 0.01, 1.513),
        (0.0, 0.5, 1.61062),  # 18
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
lens = build(table, epd=epd, angle=69.94)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=67.28)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
