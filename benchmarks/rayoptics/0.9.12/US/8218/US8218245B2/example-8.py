"""Zoom lens, 16 elements, 14.28 to 180 mm, f/3.65 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d6, d16, d22, d29
    1: (3.91233, 0.1, 21.48, 8.9, 0.56),
    2: (5.79739, 9.71, 11.98, 3.55, 16.05),
    3: (9.7093, 27.16, 7.46, 1.48, 31.84),
    4: (16.9021, 47.52, 4.7, 0.64, 40.24),
    5: (30.5603, 59.98, 1.1, 0.1, 50.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-61.336, 4.39741e-05, -1.88765e-07, 6.33712e-10, -1.12638e-12),
    23: (0.026, -1.19607e-05, -3.2058e-08, -3.16624e-10, 8.98739e-12),
    24: (-249.337, -2.013e-05, -3.24072e-07, 2.27139e-09, 1.47374e-12),
    29: (-127.935, 5.54887e-05, 7.74653e-07, -3.35567e-09, 3.33225e-11),
}  # fmt: skip


def rows(d6, d16, d22, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (75.928, 1.55, 1.85026),  # 1
        (53.25, 0.15, None),
        (52.545, 8.0, 1.43875),
        (-593.994, 0.15, None),
        (61.008, 4.3, 1.497),  # 5
        (195.019, d6, None),
        (62.48, 0.08, 1.5194),
        (68.588, 1.4, 1.883),
        (13.115, 6.2, None),
        (-43.456, 1.2, 1.59201),  # 10
        (17.953, 0.17, None),
        (18.433, 4.5, 1.68893),
        (-75.648, 3.18, None),
        (-20.745, 1.3, 1.6968),
        (21.925, 2.75, 1.801),  # 15
        (-147.418, d16, None),
        (0.0, 1.41, None),
        (32.197, 3.4, 1.497),
        (-48.659, 0.15, None),
        (24.688, 5.1, 1.58267),  # 20
        (-22.064, 1.0, 1.8061),
        (33.231, d22, None),
        (16.483, 3.8, 1.497),
        (138.428, 0.15, None),
        (52.558, 2.4, 1.51633),  # 25
        (-86.807, 0.15, None),
        (-126.753, 1.1, 1.79952),
        (16.842, 4.9, 1.51633),
        (-80.871, d29, None),
        (0.0, 4.57, 1.51633),  # 30
        (0.0, 31.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
lens = build(table, epd=epd, angle=39.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
