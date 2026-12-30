"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.249905
DISTANCE = 5.132  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (13.9304, 0.2566, 1.883),  # 1
    (0.9501, 0.3666, None),
    (0.0, 0.1466, None),
    (0.0, 1.6862, 1.883),
    (0.0, 0.0806, None),  # 5
    (0.0, 0.4692, 1.60342),
    (-1.6701, 0.0733, None),
    (0.0, 1.2463, 1.883),
    (0.0, 0.022, None),
    (0.0, 0.3299, 1.883),  # 10
    (-90.7705, 0.11, None),
    (0.0, 0.2933, 1.883),
    (0.0, 0.022, None),
    (0.0, 1.4663, 1.52),
    (0.0, 0.022, None),  # 15
    (0.0, 0.4399, 1.6228),
    (-2.6393, 0.0733, None),
    (2.2507, 0.9531, 1.65844),
    (-1.4355, 0.2786, 1.7552),
    (2.2507, 0.5572, None),  # 20
    (0.0, 0.0, None),
    (2.8607, 0.5132, 1.7725),
    (0.0, 0.9604, 1.54814),
    (0.0, 0.2933, 1.52287),
    (0.0, 0.013, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
lens = build(ROWS, angle=49.784)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
