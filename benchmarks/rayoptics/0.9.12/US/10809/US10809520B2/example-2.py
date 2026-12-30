"""Endoscope objective with an image inside, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.100219  # from F/10, not given

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.528, 1.90043),  # 1
    (-0.524, 0.545, 1.89286),
    (-0.953, 0.218, None),
    (15.047, 0.608, 1.7725),
    (-2.404, 0.615, None),  # 5
    (3.825, 0.673, 1.91082),
    (-4.485, 0.081, None),
    (1.176, 0.718, 2.001),
    (1.757, 0.178, None),
    (-5.833, 0.244, 1.89286),  # 10
    (0.642, 0.324, None),
    (-1.551, 0.475, 1.89286),
    (0.829, 0.722, 1.90043),
    (-1.587, 0.081, None),
    (1.193, 0.553, 1.89286),  # 15
    (-4.597, 0.184, None),
    (0.0, 0.148, None),
    (-0.955, 0.244, 1.84666),
    (1.671, 0.108, None),
    (-1.689, 0.534, 1.8515),  # 20
    (-1.029, 0.081, None),
    (4.851, 0.759, 1.618),
    (-0.891, 0.244, 1.89286),
    (-2.532, 1.552, None),
    (0.0, 2.558, 1.5592),  # 25
    (0.0, 0.244, 1.51633),  # 26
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, angle=77.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
