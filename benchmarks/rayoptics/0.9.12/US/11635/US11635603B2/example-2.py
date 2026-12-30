"""Zoom lens, 16 elements, 18.5 to 137.2 mm, f/3.58 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d12, d14, d23, d28
    1: (5.1676, 1.5, 2.837, 24.771, 10.025, 38.020873),
    2: (12.9596, 26.692, 4.356, 7.722, 5.509, 74.582099),
    3: (23.453, 40.261, 7.527, 3.0, 5.0, 82.02042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (21.2541, -3.64184e-06, 8.39882e-09, -3.74047e-11, 7.81914e-14),
    13: (-2.9332, 5.71903e-06, 1.09072e-08, 1.92007e-10, 2.33529e-13),
    21: (-0.4236, 5.28102e-06, 3.16504e-08, -2.35183e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (215.0175, 2.0, 1.84666),  # 1
        (64.9243, 8.1, 1.59319),
        (-376.0612, 0.1, None),
        (53.578, 5.984, 1.816),
        (179.2635, d5, None),  # 5
        (200.0, 0.15, 1.55389),
        (300.6098, 1.2, 1.772499),
        (13.3131, 6.828, None),
        (-69.6142, 1.0, 1.882997),
        (52.3687, 1.331, None),  # 10
        (34.6867, 5.185, 1.84666),
        (-34.7377, d12, None),
        (-38.0, 1.0, 1.816),
        (57.9782, d14, None),
        (0.0, 0.4, None),  # 15
        (29.8741, 3.478, 1.541617),
        (-32.8953, 0.1, None),
        (23.2358, 3.97, 1.49782),
        (-24.0338, 1.0, 1.90366),
        (-927.0383, 4.133, None),  # 20
        (-59.0463, 1.0, 1.729157),
        (13.2866, 2.719, 1.85026),
        (29.1334, d23, None),
        (-248.1379, 3.288, 1.563839),
        (-29.4441, 0.1, None),  # 25
        (49.5575, 7.799, 1.48749),
        (-16.1456, 1.301, 1.90265),
        (-34.4375, d28, None),  # 28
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
lens = build(table, epd=epd, angle=39.05)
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
