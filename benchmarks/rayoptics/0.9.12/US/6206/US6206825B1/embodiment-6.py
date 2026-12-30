"""Endoscope objective, 5 elements, 0.321 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.0160447

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0886, 1.883),  # 1
    (0.3152, 0.1196, None),
    (0.0, 0.0443, None),
    (0.0, 0.6868, 1.84666),
    (0.0, 0.0775, None),  # 5
    (-2.9903, 0.1772, 1.84666),
    (-0.6927, 0.0066, None),
    (0.0, 0.0886, 1.883),
    (0.0, 0.0576, None),
    (0.0, 0.0886, 1.51633),  # 10
    (0.0, 0.0443, None),
    (-2.185, 0.0665, 1.78472),
    (0.5047, 0.3434, 1.6968),
    (-0.8824, 0.2437, None),
    (1.163, 0.926, 1.72916),  # 15
    (0.0, 0.1772, 1.54814),
    (0.0, 0.3545, 1.514),
    (0.0, 0.1661, 1.497),
    (0.0, 0.041, None),  # 19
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
