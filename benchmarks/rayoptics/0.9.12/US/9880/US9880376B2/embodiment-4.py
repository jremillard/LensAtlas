"""Zoom lens, 16 elements, 10.19 to 38.73 mm, f/2.88 to 4.86. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d26, d30, d32
    1: (3.53819, 1.5, 18.41, 2.85, 2.83, 4.33),
    2: (6.81379, 18.66, 4.78, 8.27, 9.4, 5.96),
    3: (7.96914, 23.15, 3.24, 8.82, 13.96, 5.12),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.449467, 6.36803e-06, -9.68889e-08, -5.42751e-09),
    14: (492.473, 3.10116e-05, -3.11498e-07, -8.48583e-09),
    21: (2.38764, -3.0033e-05, 2.04655e-07, -8.87921e-09),
}  # fmt: skip


def rows(d5, d11, d26, d30, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (58.52, 1.38, 1.95906),  # 1
        (49.486, 2.26, 1.497),
        (106.201, 0.17, None),
        (40.287, 4.14, 1.456),
        (-2204.52, d5, None),  # 5
        (-385.783, 0.72, 1.95375),
        (11.428, 5.05, None),
        (-24.555, 0.62, 1.59282),
        (33.755, 0.18, None),
        (24.025, 2.0, 1.95906),  # 10
        (1298.567, d11, None),
        (0.0, 2.55, None),
        (14.471, 2.28, 1.883),
        (168.057, 2.98, None),
        (25.34, 0.75, 1.92286),  # 15
        (11.049, 0.63, None),
        (14.154, 2.21, 1.56907),
        (-20.386, 0.28, None),
        (-71.292, 0.75, 1.54814),
        (22.603, 1.0, None),  # 20
        (101.998, 1.47, 1.741),
        (83.394, 1.97, None),
        (25.039, 0.75, 1.72),
        (13.723, 1.43, None),
        (14.865, 2.3, 1.59282),  # 25
        (-140.605, d26, None),
        (-51.718, 0.75, 1.60323),
        (30.73, 0.52, None),
        (76.99, 0.98, 2.001),
        (239.026, d30, None),  # 30
        (15.854, 3.45, 1.497),
        (64.949, d32, None),
        (0.0, 3.8, 1.51633),
        (0.0, 1.0, None),  # 34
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
lens = build(table, epd=epd, angle=39.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
print(json.dumps(out))
