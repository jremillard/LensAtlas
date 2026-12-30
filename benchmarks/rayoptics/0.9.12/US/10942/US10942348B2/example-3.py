"""Endoscope objective, 6 elements, 0.725 mm, f/5.189. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.139719
OBJECT_INDEX = 1.333

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.27, 1.883),  # 1
    (0.703, 0.51, None),
    (-2.186, 0.31, 1.883),
    (0.0, 0.03, None),
    (0.0, 0.69, 1.56384),  # 5
    (-0.832, 0.08, None),
    (0.0, 0.3, 1.521),
    (0.0, 0.03, None),
    (0.0, 0.5, 1.85026),
    (-2.194, 0.05, None),  # 10
    (3.597, 0.94, 1.72916),
    (-1.356, 0.3, 1.95906),
    (0.0, 0.47, None),
    (0.0, 1.19, 1.51633),  # 14
]


def build(table, epd=EPD, angle=0.0, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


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
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=70.2, front=OBJECT_INDEX)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
