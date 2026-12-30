"""Endoscope objective, 11 elements, 1.089 mm, f/3.56, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d13, d16
    1: (0.108869, 0.15, 0.0212, 0.9745),
    2: (0.115691, 0.3633, 0.618, 0.1644),
}


def rows(d9, d13, d16):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.226, 1.379, None),
        (0.0, 0.35, 1.88815),
        (0.0, 0.48, None),
        (-8.7232, 1.6, 1.77621),  # 5
        (-2.5072, 0.32, 1.58482),
        (-3.527, 0.02, None),
        (5.4575, 0.717, 1.59667),
        (-4.8801, d9, None),
        (-5.2079, 0.3, 1.51825),  # 10
        (-4.7433, 0.24, 1.51977),
        (-34.2554, 0.1, None),
        (0.0, d13, None),
        (8.7235, 0.3, 1.59667),
        (1.1844, 0.65, 1.49846),  # 15
        (4.1376, d16, None),
        (2.9597, 0.638, 1.77621),
        (-7.5247, 0.239, None),
        (10.464, 1.0, 1.48915),
        (-2.5938, 0.35, 1.93429),  # 20
        (-21.5658, 0.15, None),
        (0.0, 0.55, 1.51825),
        (0.0, 0.596, None),
        (0.0, 0.8, 1.88815),  # 24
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
lens = build(table, epd=epd, angle=67.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
