"""Zoom lens, 18 elements, 103 to 388 mm, f/4.84 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # entrance pupil diameter, d5, d13, d18, d22, d30
    1: (21.281, 17.898, 34.045, 6.078, 20.042, 70.952038),
    2: (37.7358, 41.055, 20.108, 21.988, 8.963, 80.054237),
    3: (66.2116, 58.209, 2.0, 29.609, 8.026, 91.474649),
}


def rows(d5, d13, d18, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (257.902, 2.0, 1.90265),  # 1
        (97.659, 11.0, 1.49782),
        (-314.68, 0.1, None),
        (79.13, 10.0, 1.49782),
        (2088.342, d5, None),  # 5
        (123.691, 5.763, 1.8061),
        (-77.164, 2.0, 1.603),
        (69.162, 5.674, None),
        (-187.746, 2.0, 1.83481),
        (35.095, 4.37, 1.84666),  # 10
        (112.202, 6.514, None),
        (-44.561, 1.8, 1.83481),
        (581.099, d13, None),
        (97.574, 4.25, 1.62041),
        (-88.827, 0.1, None),  # 15
        (84.452, 2.0, 1.90366),
        (32.485, 5.655, 1.62041),
        (-240.662, d18, None),
        (0.0, 3.0, None),
        (-57.65, 1.5, 1.71999),  # 20
        (62.52, 3.298, 1.83481),
        (-209.983, d22, None),
        (91.072, 5.0, 1.48749),
        (-99.387, 2.087, None),
        (62.24, 2.0, 1.85026),  # 25
        (35.334, 5.183, 1.49782),
        (602.097, 17.041, None),
        (42.594, 4.263, 1.7552),
        (-76.745, 1.5, 1.883),
        (33.248, d30, None),  # 30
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
lens = build(table, epd=epd, angle=11.7)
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
