"""Endoscope objective, 6 elements, 1 mm, f/2.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.3861

ROWS = [  # radius (0 is flat), thickness, index
    (7.7504, 0.3347, 1.51633),  # 1
    (0.0, 0.0474, None),
    (0.0, 2.1165, 1.883),
    (0.0, 0.0185, None),
    (-26.3574, 0.1054, 1.51633),  # 5
    (26.3574, 0.087, None),
    (0.0, 0.1318, 1.883),
    (0.0, 0.4264, None),
    (0.0, 0.427, 1.72916),
    (-0.7156, 0.1397, 1.84666),  # 10
    (-1.0543, 0.0395, None),
    (1.4365, 0.5245, 1.58913),
    (-0.8092, 0.1634, 1.84666),
    (-1.8187, 0.4302, None),
    (0.0, 0.1845, 1.51633),  # 15
    (0.0, 0.00793, None),  # 16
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
lens = build(ROWS, angle=17.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
