"""Endoscope objective, 7 elements, 1 mm, f/3.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.330033

ROWS = [  # radius (0 is flat), thickness, index
    (5.1635, 0.369, 1.883),  # 1
    (0.9388, 0.6126, None),
    (3.8306, 0.2583, 1.7725),
    (2.2149, 0.9078, None),
    (2.8179, 0.5166, 1.72825),  # 5
    (-2.8179, 0.059, None),
    (0.0, 0.3247, None),
    (4.9768, 0.8119, 1.58913),
    (-0.8827, 0.2952, 1.80518),
    (-2.0002, 0.0738, None),  # 10
    (0.0, 0.369, 1.53172),
    (0.0, 0.0738, None),
    (3.0482, 0.6274, 1.6516),
    (-5.5591, 0.3026, None),
    (-1.5381, 0.2214, 1.84666),  # 15
    (-11.0629, 0.3247, None),
    (0.0, 0.7381, 1.54869),
    (0.0, -0.088485, None),  # 18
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
lens = build(ROWS, angle=66.36)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
