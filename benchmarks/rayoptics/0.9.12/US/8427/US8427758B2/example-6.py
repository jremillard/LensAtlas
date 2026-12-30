"""Zoom lens, 7 elements, 3.96 to 22.89 mm, f/2.44 to 6.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62295, 17.31, 1.5, 2.0, 4.03),
    2: (2.75765, 4.24, 8.95, 3.28, 2.85),
    3: (3.44729, 0.5, 18.26, 5.98, 0.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.741, 9.67976e-05, -6.98409e-06, 1.04787e-07, -5.4355e-10),
    2: (-0.741, 0.000551962, -1.61587e-05, -5.4985e-09, 0.0),
    3: (0.0, 0.000424502, 0.0, 0.0, 0.0),
    4: (-0.421, -6.01998e-05, 2.02543e-06, -1.93632e-07, 4.96129e-09),
    6: (-0.421, 0.000162187, -9.67061e-06, 1.03945e-06, 0.0),
    9: (0.5, -0.000351518, 0.000118876, 0.0, 0.0),
    10: (0.0, 0.000529905, 8.55582e-05, 5.19543e-06, 0.0),
    12: (0.0, 0.000618582, -1.1514e-06, 0.0, 0.0),
    14: (0.0, 0.000988417, -2.61011e-05, 6.83952e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-61.884, 0.3, 1.7432),  # 1
        (5.098, 1.35, None),
        (10.332, 2.34, 1.63493),
        (88.836, d4, None),
        (0.0, 0.1, None),  # 5
        (4.443, 2.0, 1.7432),
        (86.345, 0.3, 1.68893),
        (3.982, 0.5, None),
        (7.527, 1.8, 1.497),
        (-17.569, d10, None),  # 10
        (40.0, 0.5, 1.53071),
        (16.4, d12, None),
        (-30.0, 1.8, 1.53071),
        (-6.63, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=50.38)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
