"""Telephoto lens, 21 elements, 582 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 100.345

ROWS = [  # radius (0 is flat), thickness, index
    (209.874, 7.062, 1.53775),  # 1
    (952.422, 0.4, None),
    (91.788, 13.513, 1.433837),
    (361.924, 60.21, None),
    (66.958, 8.9, 1.437001),  # 5
    (1878.152, 2.3, 1.90265),
    (52.955, 1.2, None),
    (54.318, 8.485, 1.437001),
    (954.336, 15.349, None),
    (115.853, 6.613, 1.66382),  # 10
    (-90.371, 1.6, 1.83481),
    (221.211, 15.183, None),
    (0.0, 11.493, None),
    (-19374.039, 1.2, 1.496997),
    (46.568, 27.47, None),  # 15
    (-106.679, 2.037, 1.48749),
    (-61.741, 1.5, None),
    (-2608.847, 3.6, 1.61266),
    (-47.129, 1.2, 1.59319),
    (69.72, 2.3, None),  # 20
    (-1020.983, 1.2, 1.59349),
    (91.287, 2.0, None),
    (33.441, 7.067, 1.58144),
    (-48.899, 1.4, 1.59319),
    (173.712, 3.445, None),  # 25
    (-751.444, 1.4, 1.92286),
    (25.644, 6.052, 1.62004),
    (-1371.263, 5.043, None),
    (65.099, 9.464, 1.737999),
    (-26.31, 1.6, 1.63854),  # 30
    (-90.43, 5.913, None),
    (-46.53, 1.6, 1.883),
    (59.262, 8.391, 1.737999),
    (-30.461, 1.6, 1.883),
    (-104.675, 57.636641, None),  # 35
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
lens = build(ROWS, angle=2.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
