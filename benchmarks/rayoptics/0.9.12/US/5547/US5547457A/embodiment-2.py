"""Endoscope objective, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25005
DISTANCE = 8.7464  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (13.8491, 0.2551, 1.883),  # 1
    (0.9446, 0.3644, None),
    (0.0, 0.1458, None),
    (0.0, 1.6764, 1.883),
    (0.0, 0.0802, None),  # 5
    (0.0, 0.4665, 1.60342),
    (-1.6603, 0.0729, None),
    (0.0, 1.2391, 1.883),
    (0.0, 0.0219, None),
    (0.0, 0.328, 1.883),  # 10
    (0.0, 0.1093, None),
    (0.0, 0.2915, 1.883),
    (0.0, 0.0219, None),
    (0.0, 1.4577, 1.52),
    (0.0, 0.0219, None),  # 15
    (0.0, 0.4373, 1.6228),
    (-2.6239, 0.0729, None),
    (2.2376, 0.9475, 1.65844),
    (-1.4271, 0.277, 1.7552),
    (2.2376, 0.5539, None),  # 20
    (0.0, 0.0, None),
    (2.844, 0.5102, 1.7725),
    (0.0, 0.9548, 1.54814),
    (0.0, 0.2915, 1.52287),
    (0.0, 0.012, None),  # 25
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
lens = build(ROWS, angle=49.684)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
