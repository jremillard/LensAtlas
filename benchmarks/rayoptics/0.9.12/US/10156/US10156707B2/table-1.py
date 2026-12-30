"""Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.82 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d14, d16, d20
    1: (1.21219, 0.4, 9.94216, 4.9844, 2.64064, 0.419848),
    2: (1.74707, 1.99608, 5.13205, 9.29684, 2.89064, 0.419748),
    3: (2.90706, 7.53964, 2.83585, 11.57322, 3.8161, 0.419734),
    4: (5.1135, 12.05887, 0.59009, 14.20962, 3.56545, 0.419913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.29719e-05, 3.61922e-08, 0.0, 0.0),
    6: (0.0, -0.0021588, 3.12591e-05, 1.07858e-05, -3.73219e-07),
    7: (0.0, -0.00241357, 0.000154254, 4.62223e-07, 0.0),
    11: (0.0, -0.000532252, 0.0, 0.0, 0.0),
    12: (0.0, 0.00334168, -0.0001128, 0.0, 0.0),
    14: (4.5071, -0.0031512, -0.000267555, -9.7394e-05, 0.0),
    15: (0.0, 8.84897e-05, 8.14627e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (15.1335, 0.4, 1.84666),  # 1
        (10.8229, 2.4, 1.62263),
        (-181.0268, d3, None),
        (-74.4862, 0.3, 1.83481),
        (4.8217, 1.85, None),  # 5
        (-38.6322, 0.7, 1.53113),
        (8.2801, 0.1, None),
        (7.4753, 1.05, 1.94595),
        (17.5, d9, None),
        (0.0, 0.2, None),  # 10
        (3.8315, 2.0, 1.58913),
        (-8.3456, 0.2, None),
        (357.208, 1.1, 1.63494),
        (4.7701, d14, None),
        (25.4371, 1.3, 1.53113),  # 15
        (-39.4019, d16, None),
        (0.0, 0.21, 1.5168),
        (0.0, 0.39, None),
        (0.0, 0.5, 1.5168),
        (0.0, d20, None),  # 20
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.0921)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
