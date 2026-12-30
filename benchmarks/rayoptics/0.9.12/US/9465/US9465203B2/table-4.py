"""Zoom lens, 19 elements, 102.76 to 388.91 mm, f/5.11 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d15, d16, d26, d34
    1: (20.1096, 4.0, 25.6, 1.02, 5.13, 14.86, 62.38),
    2: (38.4481, 48.01, 12.22, 9.2, 10.33, 11.7, 65.52),
    3: (66.3669, 76.0, 3.13, 9.49, 19.13, 1.2, 76.03),
}


def rows(d5, d10, d15, d16, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (114.736, 7.77, 1.48749),  # 1
        (1355.258, 0.22, None),
        (97.981, 3.5, 1.65412),
        (53.572, 11.49, 1.497),
        (262.432, d5, None),  # 5
        (96.576, 1.6, 1.7725),
        (47.505, 16.67, None),
        (-61.975, 1.6, 1.6968),
        (48.083, 3.73, 1.84666),
        (292.065, d10, None),  # 10
        (252.575, 5.42, 1.43387),
        (-38.467, 0.15, None),
        (494.813, 4.58, 1.51742),
        (-36.452, 1.6, 2.001),
        (-79.642, d15, None),  # 15
        (0.0, d16, None),
        (-30.251, 1.4, 1.60342),
        (57.885, 4.03, 1.78472),
        (-72.58, 18.3, None),
        (-76.899, 2.7, 1.7725),  # 20
        (-39.84, 0.15, None),
        (122.835, 5.12, 1.48749),
        (-33.956, 1.4, 1.84666),
        (-98.49, 0.15, None),
        (67.381, 2.96, 1.6968),  # 25
        (-1210.507, d26, None),
        (58.845, 1.1, 1.7725),
        (24.622, 3.17, None),
        (-126.159, 2.38, 1.80518),
        (-41.139, 1.28, None),  # 30
        (-38.539, 1.1, 1.7725),
        (66.873, 9.29, None),
        (53.721, 3.87, 1.6134),
        (-530.855, d34, None),  # 34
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
lens = build(table, epd=epd, angle=11.89)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=6.18)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.18)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
