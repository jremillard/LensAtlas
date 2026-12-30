"""Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.87 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d7, d17, d23
    1: (3.15399, 15.59673, 9.1398, 9.83843, 0.838027),
    2: (4.40188, 0.88574, 6.57143, 19.91397, 0.838028),
    3: (5.02674, 0.76427, 1.2, 28.8936, 0.837905),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.4926, 7.9141e-06, 1.132e-07),
    8: (0.0, -4.1738e-05, -8.3164e-08),
    18: (0.0, 2.4155e-06, 8.0301e-08),
}  # fmt: skip


def rows(d6, d7, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (38.8376, 1.5, 1.8061),  # 1
        (9.2768, 6.5, None),
        (175.0898, 1.0, 1.729157),
        (23.9322, 1.5, None),
        (20.0633, 3.3, 1.805181),  # 5
        (99.772, d6, None),
        (0.0, d7, None),
        (22.732, 1.0, 1.592014),
        (32.5585, 2.0, 1.618),
        (-34.8847, 1.1, None),  # 10
        (0.0, 1.0, None),
        (9.2861, 2.9, 1.772499),
        (665.9355, 1.0, 1.800999),
        (7.8954, 1.3, None),
        (64.4515, 1.0, 1.882997),  # 15
        (8.5043, 3.0, 1.49782),
        (-15.6727, d17, None),
        (48.3299, 2.7, 1.603001),
        (-97.7082, 2.82, None),
        (0.0, 1.59, 1.51633),  # 20
        (0.0, 1.0, None),
        (0.0, 0.7, 1.51633),
        (0.0, d23, None),  # 23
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
lens = build(table, epd=epd, angle=44.6549)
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
