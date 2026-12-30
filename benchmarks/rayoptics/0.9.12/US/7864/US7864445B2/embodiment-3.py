"""Zoom lens, 23 elements, 72.13 to 193.98 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # entrance pupil diameter, d10, d17, d22, d42
    1: (18.0309, 2.0, 24.93, 14.05, 56.047147),
    2: (33.7497, 27.55, 12.7, 0.72, 56.045935),
    3: (48.492, 36.6, 1.08, 3.28, 56.059761),
}


def rows(d10, d17, d22, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (154.603, 2.8, 1.7495),  # 1
        (91.834, 1.82, None),
        (128.277, 6.26, 1.497),
        (46844.402, 0.1, None),
        (70.062, 6.77, 1.497),  # 5
        (161.284, 14.69, None),
        (65.841, 2.2, 1.80518),
        (55.595, 2.14, None),
        (73.336, 8.1, 1.497),
        (-1126.078, d10, None),  # 10
        (-290.777, 1.4, 1.804),
        (37.504, 5.6, None),
        (-73.093, 1.4, 1.497),
        (41.486, 5.07, 1.84666),
        (799.7, 2.56, None),  # 15
        (-62.272, 1.4, 1.6968),
        (-415.694, d17, None),
        (168.431, 4.78, 1.6779),
        (-71.564, 0.15, None),
        (522.779, 5.96, 1.497),  # 20
        (-42.691, 1.45, 1.834),
        (-143.417, d22, None),
        (0.0, 0.47, None),
        (65.579, 3.69, 1.804),
        (486.072, 0.2, None),  # 25
        (55.792, 4.53, 1.7725),
        (119.673, 1.72, None),
        (-280.885, 1.6, 1.74),
        (42.162, 8.01, 1.497),
        (-92.505, 3.2, None),  # 30
        (6746.347, 4.01, 1.80518),
        (-56.524, 1.4, 1.58313),
        (36.693, 4.77, None),
        (-68.887, 1.4, 1.744),
        (1408.706, 3.59, None),  # 35
        (206.28, 3.77, 1.804),
        (-86.805, 4.46, None),
        (262.909, 9.45, 1.48749),
        (-30.304, 2.0, 1.834),
        (-99.893, 5.0, None),  # 40
        (108.663, 2.68, 1.834),
        (282.792, d42, None),  # 42
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=17.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
