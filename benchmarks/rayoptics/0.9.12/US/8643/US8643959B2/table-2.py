"""Zoom lens, 8 elements, 5.16 to 39 mm, f/3.28 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # entrance pupil diameter, d4, d10, d16, d18, d20
    1: (1.57317, 0.4, 16.84, 4.47, 4.67, 1.45607),
    2: (2.83059, 4.38, 5.98, 2.81, 10.56, 1.46007),
    3: (6.41447, 14.59, 0.83, 14.9, 10.17, 1.46455),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.40887, 0.00098713, -1.25523e-06, 1.88112e-08),
    13: (-129.108, 2.22366e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (20.269, 0.45, 1.92286),
        (15.575, 2.0, 1.7725),
        (109.116, d4, None),
        (221.12, 0.4, 1.883),  # 5
        (6.105, 2.75, None),
        (-12.882, 0.4, 1.883),
        (-108.916, 0.1, None),
        (17.878, 1.2, 1.95906),
        (-138.781, d10, None),  # 10
        (0.0, -0.4, None),
        (4.542, 1.75, 1.58313),
        (-38.384, 0.2, None),
        (4.916, 0.6, 1.95906),
        (3.317, 1.4, None),  # 15
        (0.0, d16, None),
        (17.996, 1.05, 1.51633),
        (-266.369, d18, None),
        (0.0, 0.8, 1.51633),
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=5.67)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
