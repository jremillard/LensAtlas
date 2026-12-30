"""Endoscope objective, 6 elements, 1 mm, f/2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.396825

ROWS = [  # radius (0 is flat), thickness, index
    (0.805, 0.1778, 1.51633),  # 1
    (0.0, 0.0252, None),
    (0.0, 1.1242, 1.883),
    (0.0, 0.0098, None),
    (-1.4451, 0.056, 1.51633),  # 5
    (1.4451, 0.0462, None),
    (0.0, 0.07, 1.883),
    (0.0, 0.2542, None),
    (0.0, 0.2268, 1.72916),
    (-0.3801, 0.0742, 1.84666),  # 10
    (-0.56, 0.021, None),
    (0.763, 0.2786, 1.58913),
    (-0.4298, 0.0868, 1.84666),
    (-0.966, 0.2008, None),
    (0.0, 0.098, 1.51633),  # 15
    (0.0, 0.004055, None),  # 16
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
lens = build(ROWS, angle=9.806)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
