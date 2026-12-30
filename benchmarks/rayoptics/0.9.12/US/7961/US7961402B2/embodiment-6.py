"""Zoom lens, 20 elements, 25.68 to 340.96 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d6, d14, d20, d23, d30, d36
    1: (7.33714, 2.0, 34.121, 2.185, 8.092, 3.042, 39.012004),
    2: (19.978, 48.676, 12.526, 5.629, 4.648, 8.222, 55.479843),
    3: (58.7862, 82.082, 2.0, 8.103, 2.174, 1.6, 73.257249),
}


def rows(d6, d14, d20, d23, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (189.894, 2.5, 1.834),  # 1
        (72.94, 0.0, None),
        (72.94, 10.2, 1.43775),
        (-406.625, 0.15, None),
        (70.308, 8.5, 1.60311),  # 5
        (573.023, d6, None),
        (37.658, 1.3, 1.834),
        (20.99, 6.68, None),
        (202.948, 1.3, 1.8061),
        (18.409, 4.86, 1.78472),  # 10
        (62.423, 5.06, None),
        (-24.503, 1.1, 1.7725),
        (45.211, 2.91, 1.80518),
        (-88.641, d14, None),
        (0.0, 1.0, None),  # 15
        (34.144, 3.49, 1.62041),
        (-74.9, 0.1, None),
        (47.719, 4.09, 1.48749),
        (-28.748, 1.1, 1.80518),
        (-107.421, d20, None),  # 20
        (-35.28, 1.2, 1.713),
        (20.846, 2.7, 1.78472),
        (61.066, d23, None),
        (269.415, 3.92, 1.48749),
        (-24.422, 0.12, None),  # 25
        (71.902, 2.84, 1.618),
        (-91.6, 0.75, None),
        (29.644, 5.22, 1.497),
        (-25.09, 1.2, 1.8061),
        (110.292, d30, None),  # 30
        (-165.614, 1.2, 1.8061),
        (38.079, 3.19, None),
        (-322.381, 1.2, 1.7725),
        (32.457, 0.1, None),
        (29.793, 3.39, 1.74077),  # 35
        (-89.105, d36, None),  # 36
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
lens = build(table, epd=epd, angle=30.3)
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
