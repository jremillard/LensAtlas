"""Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.73 to 6.86. RayOptics 0.9.12.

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
    1: (1.24089, 0.4, 9.71788, 4.96639, 2.95273, 0.600288),
    2: (1.8068, 2.01602, 4.99023, 8.70236, 3.7944, 0.600594),
    3: (2.90273, 6.4212, 2.60992, 12.25371, 4.5536, 0.600996),
    4: (5.09388, 10.73069, 0.57221, 15.59826, 3.5, 0.601378),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.78584e-05, 3.60592e-08, 0.0),
    6: (0.0, -0.00322885, 0.000215898, -3.33463e-06),
    7: (0.0, -0.00366232, 0.000284074, -7.45119e-06),
    11: (0.0, -0.00053788, 0.0, 0.0),
    12: (0.0, 0.00251208, 0.0, 0.0),
    14: (1.9047, 0.00177634, 0.000199194, 7.55455e-05),
    15: (0.0, 0.000164792, 5.11434e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (13.6018, 0.4, 1.84666),  # 1
        (10.0291, 2.4, 1.62263),
        (-311.9862, d3, None),
        (-85.9677, 0.3, 1.83481),
        (4.4709, 2.0, None),  # 5
        (-51.9445, 0.6, 1.53113),
        (8.4843, 0.1, None),
        (8.0908, 1.0, 1.94595),
        (20.0, d9, None),
        (0.0, 0.2, None),  # 10
        (3.7526, 2.4, 1.58913),
        (-8.7294, 0.2, None),
        (-77.3329, 0.6, 1.63494),
        (5.4214, d14, None),
        (27.1715, 1.3, 1.53113),  # 15
        (-35.0002, d16, None),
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
lens = build(table, epd=epd, angle=41.7691)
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
