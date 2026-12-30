"""Endoscope objective, 10 elements, 1.124 mm, f/3.48, two focus positions. RayOptics 0.9.12.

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
    1: (0.112398, 0.15, 0.3002, 0.7108),
    2: (0.124764, 0.6298, 0.2621, 0.2691),
}


def rows(d9, d12, d15):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.34, 1.88815),  # 1
        (1.3136, 1.173, None),
        (0.0, 0.45, 1.51825),
        (0.0, 1.04, None),
        (-22.0438, 1.6, 1.77621),  # 5
        (-1.9707, 0.32, 1.58482),
        (-5.4934, 0.02, None),
        (3.1357, 0.717, 1.59667),
        (-11.8675, d9, None),
        (-29.3373, 0.4, 1.85504),  # 10
        (5.4879, 0.1, None),
        (0.0, d12, None),
        (146.8933, 0.3, 1.6734),
        (1.2019, 0.65, 1.53947),
        (27.7287, d15, None),  # 15
        (3.1252, 1.2, 1.77621),
        (-11.8652, 0.241, None),
        (11.7363, 1.5, 1.53947),
        (-2.0431, 0.35, 1.97189),
        (-4.0454, 0.124, None),  # 20
        (0.0, 0.35, 1.51825),
        (0.0, 0.934, None),
        (0.0, 0.8, 1.88815),  # 23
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
lens = build(table, epd=epd, angle=65.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
