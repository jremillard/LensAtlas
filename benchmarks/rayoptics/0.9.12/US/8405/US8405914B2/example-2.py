"""Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21, d25
    1: (1.7005, 0.45, 5.07, 4.512, 3.282, 2.809, 0.576066),
    2: (2.42437, 2.385, 3.135, 2.463, 3.333, 4.807, 0.560579),
    3: (3.47602, 4.141, 1.379, 0.5, 3.018, 7.085, 0.590139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000179454, -4.5363e-06, 5.85513e-07, -2.46516e-08, 4.01958e-10),
    6: (0.0, -6.34659e-06, -5.68418e-06, 1.19784e-06, -6.70188e-08, 1.3468e-09),
    13: (0.0, -0.00015957, 3.28915e-05, -1.19704e-05, 1.29497e-06, 0.0),
    15: (0.0, -0.000429528, -5.87287e-06, 3.90181e-06, -4.27847e-07, 0.0),
    20: (0.0, 0.000345535, 7.80149e-05, -1.23397e-05, 1.51306e-06, 0.0),
    21: (0.0, 0.000338841, 0.000119397, -2.88552e-05, 3.14864e-06, 0.0),
    22: (0.0, -0.00298757, 0.000295357, -2.68969e-05, 1.6383e-06, -3.59111e-08),
    23: (0.0, -0.0056803, 0.000481696, -4.11415e-05, 2.32371e-06, -4.76451e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.94595),  # 1
        (17.45, 1.08, None),
        (0.0, 7.24, 1.84666),
        (0.0, 0.2, None),
        (11.212, 2.4, 1.80139),  # 5
        (-19.301, d6, None),
        (-19.93, 0.5, 1.90366),
        (9.774, 0.92, None),
        (-24.206, 0.5, 1.72916),
        (5.522, 1.16, 1.94595),  # 10
        (14.45, d11, None),
        (0.0, 0.94, None),
        (10.943, 0.9, 1.80892),
        (25.943, d14, None),
        (8.62, 1.18, 1.58313),  # 15
        (-95.693, 1.24, None),
        (12.19, 0.55, 1.90366),
        (4.705, 2.1, 1.497),
        (-10.199, d19, None),
        (10.665, 0.95, 1.607),  # 20
        (4.834, d21, None),
        (10.946, 1.54, 1.53048),
        (12.692, 2.82, None),
        (0.0, 1.1, 1.51633),
        (0.0, d25, None),  # 25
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
lens = build(table, epd=epd, angle=29.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
