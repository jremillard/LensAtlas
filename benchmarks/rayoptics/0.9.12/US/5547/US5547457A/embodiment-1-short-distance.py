"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.250017
DISTANCE = 10.3374  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2872, 1.883),  # 1
    (0.8902, 0.4307, None),
    (0.0, 0.5528, None),
    (0.0, 0.7897, 1.6393),
    (-1.5549, 0.4666, None),  # 5
    (68.4235, 0.323, 1.883),
    (0.0, 0.1077, None),
    (0.0, 0.2872, 1.883),
    (0.0, 0.0215, None),
    (0.0, 1.4358, 1.52),  # 10
    (0.0, 0.0215, None),
    (0.0, 0.4307, 1.6228),
    (-2.5844, 0.0718, None),
    (2.2039, 0.9332, 1.65844),
    (-1.4056, 0.2728, 1.7552),  # 15
    (2.2039, 0.5456, None),
    (0.0, 0.0, None),
    (2.8011, 0.5025, 1.7725),
    (0.0, 0.9404, 1.54814),
    (0.0, 0.2872, 1.52287),  # 20
    (0.0, 0.011, None),  # 21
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
lens = build(ROWS, angle=50.17)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
