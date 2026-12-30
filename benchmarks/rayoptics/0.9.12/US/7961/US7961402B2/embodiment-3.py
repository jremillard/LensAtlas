"""Zoom lens, 20 elements, 25.7 to 339.88 mm, f/3.5 to 5.8. RayOptics 0.9.12.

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
    1: (7.34286, 2.1, 41.822, 2.284, 6.028, 3.281, 39.003331),
    2: (18.5185, 39.636, 13.892, 3.398, 4.913, 9.162, 61.051676),
    3: (58.6, 71.304, 2.0, 6.057, 2.254, 1.6, 80.497522),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (189.013, 2.8, 1.834),  # 1
        (69.063, 11.2, 1.43875),
        (-315.746, 0.15, None),
        (66.883, 8.923, 1.60311),
        (820.261, d5, None),  # 5
        (38.94, 1.3, 1.835),
        (21.527, 5.111, None),
        (190.368, 1.3, 1.80717),
        (21.947, 4.5, 1.78472),
        (61.726, 5.401, None),  # 10
        (-24.456, 1.1, 1.7725),
        (50.434, 3.15, 1.80518),
        (-82.146, d13, None),
        (0.0, 1.0, None),
        (32.588, 4.091, 1.62299),  # 15
        (-77.064, 0.1, None),
        (52.177, 4.548, 1.48749),
        (-28.113, 1.1, 1.80518),
        (-131.356, d19, None),
        (-36.235, 1.2, 1.713),  # 20
        (20.709, 3.116, 1.78472),
        (61.774, d22, None),
        (293.391, 3.949, 1.48749),
        (-23.986, 0.1, None),
        (74.402, 2.77, 1.618),  # 25
        (-95.932, 0.1, None),
        (30.415, 5.102, 1.497),
        (-25.537, 1.2, 1.801),
        (103.525, d29, None),
        (-168.81, 1.2, 1.8061),  # 30
        (36.377, 1.374, None),
        (-339.625, 1.2, 1.7725),
        (32.83, 0.1, None),
        (30.13, 8.299, 1.74077),
        (-81.09, d35, None),  # 35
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
