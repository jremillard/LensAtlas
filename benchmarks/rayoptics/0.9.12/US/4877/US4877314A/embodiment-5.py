"""Endoscope objective, 9 elements, 1 mm, f/2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.374532

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1717, 1.51633),  # 1
    (-1.9275, 0.0258, None),
    (0.5198, 0.2986, 1.6516),
    (-1.8294, 0.0688, 1.80518),
    (1.9696, 0.2585, None),  # 5
    (-1.4308, 0.0286, 1.72916),
    (0.3148, 0.0572, None),
    (0.0, 0.0057, None),
    (-0.664, 0.124, 1.58913),
    (-0.1236, 0.1192, 1.66998),  # 10
    (-0.4342, 0.1898, None),
    (4.0835, 0.1097, 1.8061),
    (-0.4992, 0.0143, None),
    (0.4058, 0.1812, 1.60311),
    (-0.4058, 0.0572, 1.80518),  # 15
    (0.6743, 0.2022, None),
    (0.0, 0.0668, 1.56384),
    (0.0, -0.005509, None),  # 18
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
lens = build(ROWS, angle=6.549)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
