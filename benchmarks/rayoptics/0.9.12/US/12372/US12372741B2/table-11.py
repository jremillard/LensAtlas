"""Telephoto lens, 20 elements, 779.95 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 97.4938

ROWS = [  # radius (0 is flat), thickness, index
    (136.085, 11.698, 1.433837),  # 1
    (2886.82, 93.585, None),
    (84.536, 3.0, 1.90043),
    (57.13, 11.614, 1.437001),
    (342.893, 1.0, None),  # 5
    (77.48, 12.561, 1.496997),
    (-125.841, 2.8, 1.58913),
    (56.63, 2.0, None),
    (49.759, 4.345, 1.66382),
    (60.512, 51.451, None),  # 10
    (0.0, 13.975, None),
    (-1013.842, 1.4, 1.48749),
    (88.13, 30.918, None),
    (-77.126, 3.0, 1.48749),
    (-53.565, 2.0, None),  # 15
    (-3867.417, 4.0, 1.61772),
    (-42.148, 1.2, 1.59319),
    (116.314, 1.2, None),
    (0.0, 1.2, 1.59349),
    (81.561, 3.0, None),  # 20
    (40.019, 6.7, 1.53172),
    (-37.697, 1.5, 1.59319),
    (238.406, 3.118, None),
    (345.221, 1.5, 1.92286),
    (38.137, 5.3, 1.60342),  # 25
    (-123.17, 14.48, None),
    (62.684, 6.5, 1.62004),
    (-35.175, 1.5, 1.59319),
    (189.726, 4.455, None),
    (-79.833, 1.5, 1.883),  # 30
    (36.649, 8.0, 1.737999),
    (-30.82, 1.5, 1.883),
    (-167.72, 87.551189, None),  # 33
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
out["bf"] = focus(lens)
lens = build(ROWS, angle=1.57)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
