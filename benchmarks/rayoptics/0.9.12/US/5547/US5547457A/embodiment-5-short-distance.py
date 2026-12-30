"""Endoscope objective, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.25011
DISTANCE = 7.6023  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5263, 1.883),  # 1
    (2.1544, 0.6433, None),
    (0.0, 0.1754, None),
    (0.0, 6.4327, 1.883),
    (0.0, 0.0585, None),  # 5
    (5.5731, 0.5848, 1.84666),
    (0.0, 0.4327, None),
    (0.0, 0.0351, None),
    (0.0, 0.5848, 1.51633),
    (-46.7626, 0.4912, None),  # 10
    (0.0, 0.4678, 1.51633),
    (0.0, 0.2339, None),
    (0.0, 0.8187, 1.51633),
    (-3.6912, 0.269, None),
    (2.9041, 1.9415, 1.7725),  # 15
    (-2.9041, 0.4094, 1.78472),
    (9.2398, 0.7135, None),
    (0.0, 0.7368, 1.51633),
    (0.0, 0.026, None),  # 19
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
lens = build(ROWS, angle=60.344)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
