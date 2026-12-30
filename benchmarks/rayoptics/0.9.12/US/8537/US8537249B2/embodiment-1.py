"""Zoom lens, 15 elements, 17.5102 to 82.4514 mm, f/3.6056 to 5.76841. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d15, d19, d24, d26
    1: (4.85639, 1.0, 27.4284, 1.6558, 3.1, 16.0542, 14.950131),
    2: (7.68387, 15.3826, 11.9913, 2.7102, 7.2621, 11.8921, 14.950183),
    3: (14.2936, 27.5197, 1.0, 1.5644, 11.7759, 7.3786, 14.94961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.68276e-06, -7.0177e-10, 0.0, 0.0),
    7: (0.0, 6.7085e-06, -1.69169e-07, 2.77845e-09, -2.11675e-11),
    15: (0.0, 8.00986e-05, 2.24469e-07, -7.00519e-10, 3.20233e-11),
    17: (0.0, -8.47688e-06, 2.0265e-07, -1.08409e-08, 2.03356e-10),
    26: (0.0, 7.93948e-06, -5.27311e-08, 1.48156e-11, 4.16705e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.2046, 1.2, 1.84666),  # 1
        (29.6988, 8.1043, 1.72916),
        (-489.5563, 0.1436, 1.5134),
        (-312.868, d4, None),
        (-277.3553, 0.95, 1.91082),  # 5
        (12.9773, 3.8376, None),
        (-35.4421, 1.2, 1.694),
        (31.6782, 0.15, None),
        (22.2216, 2.3852, 1.94595),
        (182.3018, d10, None),  # 10
        (13.5583, 3.0013, 1.68893),
        (66.9335, 0.15, None),
        (23.9304, 0.6, 1.90366),
        (9.5518, 3.4507, 1.5067),
        (315.4854, d15, None),  # 15
        (0.0, 3.5, None),
        (31.8249, 3.2047, 1.587),
        (-10.701, 0.5, 1.84666),
        (-19.1989, d19, None),
        (60.6783, 0.6, 1.91082),  # 20
        (13.211, 2.191, None),
        (-10.4201, 0.5, 1.7725),
        (775.0351, 3.1907, 1.7495),
        (-12.0131, d24, None),
        (22.9093, 4.9523, 1.5067),  # 25
        (-448.7365, d26, None),  # 26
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
lens = build(table, epd=epd, angle=34.9581)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.4609)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.1446)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
