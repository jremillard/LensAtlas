"""Zoom lens, 20 elements, 25.52 to 339.95 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d22, d29, d35
    1: (7.29143, 2.1, 36.781, 2.127, 8.346, 2.91, 39.002625),
    2: (19.2308, 45.222, 12.58, 5.678, 4.795, 9.052, 57.062774),
    3: (58.6121, 79.946, 2.0, 8.294, 2.18, 1.6, 75.080957),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (174.827, 2.8, 1.834),  # 1
        (71.176, 10.147, 1.43875),
        (-489.941, 0.15, None),
        (69.379, 8.5, 1.60311),
        (554.596, d5, None),  # 5
        (41.357, 1.3, 1.83499),
        (20.955, 6.088, None),
        (151.746, 1.3, 1.80999),
        (25.428, 3.826, 1.78472),
        (63.835, 5.945, None),  # 10
        (-24.253, 1.1, 1.7725),
        (40.038, 3.181, 1.80518),
        (-84.137, d13, None),
        (0.0, 1.0, None),
        (35.724, 3.931, 1.62299),  # 15
        (-64.205, 0.1, None),
        (47.229, 4.361, 1.48749),
        (-28.415, 1.1, 1.80518),
        (-116.59, d19, None),
        (-39.397, 1.2, 1.713),  # 20
        (22.236, 2.607, 1.78472),
        (71.484, d22, None),
        (548.548, 3.691, 1.48749),
        (-24.766, 0.1, None),
        (77.236, 2.64, 1.618),  # 25
        (-103.67, 0.1, None),
        (30.289, 5.06, 1.497),
        (-24.046, 1.2, 1.801),
        (96.09, d29, None),
        (-159.931, 1.2, 1.8061),  # 30
        (34.628, 3.647, None),
        (-7992.498, 1.2, 1.7725),
        (34.567, 0.1, None),
        (30.391, 3.317, 1.74077),
        (-95.101, d35, None),  # 35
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
lens = build(table, epd=epd, angle=30.4)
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
