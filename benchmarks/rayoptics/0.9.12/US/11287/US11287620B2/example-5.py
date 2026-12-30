"""Zoom lens, 22 elements, 72.08 to 291.3 mm, f/4.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # entrance pupil diameter, d5, d18, d24, d33, d39, d41
    1: (15.6696, 2.95, 22.612, 4.607, 26.459, 43.018, 1.004144),
    2: (26.4706, 26.251, 14.011, 13.208, 17.858, 51.619, 1.00364),
    3: (49.3729, 44.619, 2.0, 25.219, 5.847, 63.631, 0.997037),
}


def rows(d5, d18, d24, d33, d39, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (139.763, 4.5, 1.48749),  # 1
        (-4443.525, 0.2, None),
        (68.823, 1.95, 1.85883),
        (49.243, 8.4, 1.497),
        (688.357, d5, None),  # 5
        (81.37, 1.34, 1.83481),
        (37.593, 6.1, 1.5941),
        (858.649, 3.0, None),
        (-236.261, 1.0, 1.6516),
        (24.526, 1.4, None),  # 10
        (24.395, 2.6, 1.7552),
        (38.249, 16.46, None),
        (-221.191, 1.0, 1.91082),
        (122.37, 2.0, None),
        (-118.823, 3.4, 1.62004),  # 15
        (-37.301, 1.2, 1.8707),
        (33.219, 2.9, 1.89286),
        (288.78, d18, None),
        (0.0, 2.0, None),
        (438.709, 3.93, 1.804),  # 20
        (-56.933, 0.2, None),
        (31.295, 6.26, 1.53775),
        (-45.961, 1.2, 1.8081),
        (-390.14, d24, None),
        (-73.691, 1.0, 2.0509),  # 25
        (74.99, 3.04, 1.497),
        (-81.076, 0.2, None),
        (40.313, 3.0, 1.8061),
        (-193.599, 2.0, None),
        (276.35, 1.8, 1.84666),  # 30
        (-54.629, 1.2, None),
        (-46.398, 0.95, 1.7725),
        (38.565, d33, None),
        (134.664, 2.9, 1.68893),
        (-51.606, 3.28, None),  # 35
        (-23.022, 1.15, 1.95375),
        (-135.545, 0.2, None),
        (-460.628, 2.9, 1.56732),
        (-47.532, d39, None),
        (0.0, 1.5, 1.51633),  # 40
        (0.0, d41, None),  # 41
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
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
lens = build(table, epd=epd, angle=16.3)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
print(json.dumps(out))
