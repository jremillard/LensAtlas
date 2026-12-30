"""Endoscope objective with an image inside, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.0999113  # from F/10, not given

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 2.001),  # 1
    (0.0, 0.15, None),
    (0.0, 0.373, 1.95375),
    (-0.558, 0.102, None),
    (-0.384, 0.284, 1.80518),  # 5
    (-0.638, 0.283, None),
    (6.354, 0.48, 1.7725),
    (-1.359, 0.835, None),
    (3.334, 1.103, 1.80518),
    (-3.062, 0.064, None),  # 10
    (1.083, 0.395, 1.80518),
    (5.769, 0.088, None),
    (-2.007, 0.191, 1.51633),
    (0.533, 0.187, None),
    (-1.067, 0.574, 1.76182),  # 15
    (0.653, 0.459, 1.788),
    (-1.221, 0.064, None),
    (0.688, 0.757, 1.788),
    (1.82, 0.192, None),
    (-0.396, 0.191, 1.80518),  # 20
    (1.861, 0.064, None),
    (-2.1, 0.37, 1.62041),
    (-0.778, 0.064, None),
    (2.787, 0.75, 1.762),
    (-0.81, 0.191, 1.788),  # 25
    (-2.108, 0.533, None),
    (0.0, 1.975, 1.5592),  # 27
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, angle=59.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
