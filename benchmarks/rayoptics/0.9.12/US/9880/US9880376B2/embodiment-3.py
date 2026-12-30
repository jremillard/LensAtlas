"""Zoom lens, 16 elements, 10.31 to 39.16 mm, f/2.4 to 3.84. RayOptics 0.9.12.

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
    1: (4.29583, 0.85, 23.17, 1.82, 5.08, 3.01),
    2: (6.82883, 12.05, 7.01, 2.64, 7.94, 7.39),
    3: (10.1979, 26.34, 2.53, 1.82, 4.74, 15.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.397031, -2.96707e-05, 7.00951e-08, -2.29304e-09),
    14: (16.3357, 2.62704e-05, 2.77825e-07, -2.52376e-09),
    21: (-75.5889, 2.3238e-06, 2.61899e-07, -6.88004e-09),
}  # fmt: skip


def rows(d5, d11, d26, d30, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (61.699, 1.29, 2.00069),  # 1
        (48.638, 2.22, 1.497),
        (115.615, 0.17, None),
        (39.55, 3.44, 1.497),
        (345.681, d5, None),  # 5
        (-530.324, 0.8, 2.0033),
        (12.541, 4.9, None),
        (-28.125, 0.68, 1.53775),
        (41.668, 0.29, None),
        (25.897, 2.27, 1.95906),  # 10
        (-1354.956, d11, None),
        (0.0, 2.55, None),
        (14.421, 2.6, 1.883),
        (124.769, 3.35, None),
        (37.704, 0.6, 1.84666),  # 15
        (10.974, 0.3, None),
        (13.112, 2.88, 1.56907),
        (-24.623, 0.17, None),
        (-56.698, 0.75, 1.54814),
        (17.421, 0.81, None),  # 20
        (73.621, 1.49, 1.883),
        (71.695, 1.51, None),
        (16.259, 3.32, 1.56907),
        (-12.559, 0.34, None),
        (-11.758, 0.75, 1.7859),  # 25
        (-29.598, d26, None),
        (679.067, 0.6, 1.757),
        (21.577, 1.59, None),
        (46.498, 1.37, 1.90366),
        (-141.491, d30, None),  # 30
        (-174.01, 0.58, 1.69895),
        (711.809, d32, None),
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
lens = build(table, epd=epd, angle=38.9)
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
