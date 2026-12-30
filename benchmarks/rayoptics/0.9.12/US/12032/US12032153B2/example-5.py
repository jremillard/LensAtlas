"""Endoscope objective, 6 elements, 1 mm, f/3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.326797

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3816, 1.88815),  # 1
    (1.2607, 1.3172, None),
    (-8.3502, 0.8333, 1.83932),
    (-3.7874, 0.7949, None),
    (0.0, 1.1423, 1.88815),  # 5
    (-3.2268, 0.0795, None),
    (0.0, 0.0477, None),
    (0.0, 0.6359, 1.49557),
    (0.0, 0.5873, None),
    (5.4054, 1.3514, 1.88815),  # 10
    (-1.5808, 0.4769, 1.97189),
    (-8.5141, 0.5984, None),
    (5.5644, 0.9539, 1.51825),
    (0.0, 0.0318, None),
    (0.0, 0.7949, 1.6135),  # 15
    (0.0, 0.0, None),  # 16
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
lens = build(ROWS, angle=80.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
