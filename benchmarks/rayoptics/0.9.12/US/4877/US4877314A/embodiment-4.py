"""Endoscope objective, 6 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.4

ROWS = [  # radius (0 is flat), thickness, index
    (0.9491, 0.185, 1.6968),  # 1
    (0.0, 0.0435, None),
    (0.0, 0.6095, 1.8061),
    (0.0, 0.0653, None),
    (-1.7941, 0.1088, 1.64769),  # 5
    (1.123, 0.0435, None),
    (0.0, 0.1088, 1.51633),
    (0.0, 0.2177, None),
    (-3.2788, 0.0871, 1.78472),
    (1.0923, 0.2177, 1.6968),  # 10
    (-0.6532, 0.0435, None),
    (0.7175, 0.283, 1.58913),
    (-0.5087, 0.0871, 1.78472),
    (-1.1008, 0.2815, None),
    (0.0, 0.2177, 1.62004),  # 15
    (0.0, 0.012448, None),  # 16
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
lens = build(ROWS, angle=10.849)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
