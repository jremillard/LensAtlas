"""Zoom lens, 18 elements, 12.4002 to 48.4948 mm, f/4.1032 to 4.1091. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d2, d11, d27, d29
    1: (1.23994, 1e10, 1.0, 41.2343, 2.2994, 4.6331),
    2: (2.3996, 1e10, 18.688, 14.8729, 3.1401, 14.4578),
    3: (4.84941, 1e10, 39.8788, 1.8, 2.3042, 35.708),
    4: (1.21001, 117.9999, 1.0, 41.2343, 3.027, 3.9055),
    5: (2.18593, 116.0079, 13.638, 14.8729, 4.7519, 12.846),
    6: (4.46169, 87.4758, 39.8738, 1.8, 5.6427, 32.3695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.05256e-05, -7.71686e-08, 1.39025e-09, -7.53929e-12, 1.54103e-14),
    6: (-2.0659, 1.65972e-05, -8.91756e-08, 1.44815e-09, -9.11239e-12, 1.6852e-14),
    13: (-0.4968, -8.90716e-06, -3.63667e-08, 3.16922e-10, -3.36685e-12, 1.21169e-14),
    26: (-2.1426, 5.71665e-06, -4.03507e-09, -2.79675e-09, 2.97656e-11, 4.90854e-14),
    27: (0.0039, 1.2699e-06, 4.10245e-08, -5.32603e-09, 4.19031e-11, 0.0),
}  # fmt: skip


def rows(d2, d11, d27, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (65.0021, 6.0182, 1.618),  # 1
        (208.6666, d2, None),
        (155.8807, 1.5, 1.8707),
        (16.0, 6.0104, None),
        (98.7797, 1.5, 1.72903),  # 5
        (24.0807, 4.721, None),
        (-70.3366, 6.5726, 1.6727),
        (-15.7148, 1.1, 1.8707),
        (-94.8015, 0.2, None),
        (80.9687, 4.6621, 1.738),  # 10
        (-45.3782, d11, None),
        (0.0, 1.2, None),
        (18.9463, 0.15, 1.5361),
        (19.9276, 4.3209, 1.7432),
        (-338.4212, 0.2, None),  # 15
        (65.1971, 0.8, 1.48749),
        (21.8634, 3.0, None),
        (32.3661, 1.0, 1.90366),
        (11.3676, 5.4183, 1.618),
        (-110.495, 1.0, None),  # 20
        (-2558.7169, 0.8, 1.85478),
        (14.1244, 3.0765, 1.92286),
        (45.6862, 1.1217, None),
        (56.7504, 0.8, 1.8707),
        (20.4783, 0.2, None),  # 25
        (15.2031, 4.5847, 1.497),
        (-20.4871, d27, None),
        (71.7674, 0.8, 1.83481),
        (20.0798, d29, None),
        (227.4254, 3.7769, 1.84666),  # 30
        (-48.7181, 0.2, None),
        (-82.9567, 1.1, 1.83481),
        (0.0, 14.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 35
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=52.4982)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=30.4487)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=16.1929)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
