"""Zoom lens, 17 elements, 7.35 to 74.5 mm, f/3.61 to 5.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d23, d31, d33
    1: (2.03601, 1.2149, 13.8535, 3.1393, 2.5024, 1.853725),
    2: (5.09542, 15.5469, 4.0637, 1.7824, 17.9978, 1.853877),
    3: (13.3752, 29.0559, 0.9995, 1.3411, 20.154, 1.854351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.2233e-05, -2.7454e-06, 8.2135e-08, -3.2172e-09),
    20: (2.3604, 3.78e-05, 1.0338e-06, 7.3947e-08, -5.6406e-09),
    25: (-1.7362, 0.00013086, 1.6933e-06, -7.4165e-08, 1.7337e-09),
}  # fmt: skip


def rows(d5, d13, d23, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (59.0197, 2.0, 1.85026),  # 1
        (29.4875, 7.5, 1.49782),
        (-1140.2527, 0.1, None),
        (28.3176, 4.0, 1.603001),
        (145.0, d5, None),  # 5
        (70.0, 1.0, 1.773766),
        (6.6128, 3.5, None),
        (-21.1315, 0.9, 1.816),
        (27.6417, 0.1, None),
        (13.4784, 3.0, 1.84666),  # 10
        (-16.7052, 0.4, None),
        (-12.6581, 0.9, 1.816),
        (44.0118, d13, None),
        (0.0, 0.4, None),
        (12.5722, 2.0, 1.603001),  # 15
        (-31.9297, 0.1, None),
        (16.7784, 2.0, 1.49782),
        (-12.2167, 0.8, 1.755199),
        (0.0, 1.5, None),
        (-24.4716, 0.9, 1.773766),  # 20
        (11.8063, 1.4, 1.805181),
        (37.9222, 1.0, None),
        (0.0, d23, None),
        (17.006, 2.2, 1.6935),
        (-20.8111, 0.1, None),  # 25
        (19.28, 2.0, 1.48749),
        (-14.6984, 0.9, 1.804398),
        (23.2799, 8.0, None),
        (26.8129, 2.2, 1.48749),
        (-38.5349, 0.9, 1.749504),  # 30
        (-249.6411, d31, None),
        (0.0, 2.0, 1.54437),
        (0.0, d33, None),  # 33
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
lens = build(table, epd=epd, angle=39.4)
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
