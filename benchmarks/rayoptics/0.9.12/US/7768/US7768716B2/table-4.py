"""Zoom lens, 4 elements, 3.2 to 8.5 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3

POSITIONS = {  # entrance pupil diameter, d2, d7
    1: (1.14286, 3.95, 2.01),
    2: (1.38889, 2.1, 3.35),
    3: (1.63462, 0.78, 5.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.5169, -0.021335, 0.0063053, -0.00054714),
    2: (2.9441, -0.03089, 0.008085, -0.0007381),
    4: (-1.4468, 0.0043351, 0.0010293, -0.0019064),
    5: (-0.1228, 0.047204, -0.015997, 0.0028091),
    7: (-0.6647, -0.032923, 0.073056, -0.029607),
    8: (-2.1618, 0.021542, -0.0063161, 0.00045745),
}  # fmt: skip


def rows(d2, d7):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.323, 0.44, 1.497),  # 1
        (4.922, d2, None),
        (0.0, 0.27, None),
        (1.844, 0.9, 1.51633),
        (-2.442, 0.39, None),  # 5
        (40.886, 0.71, 1.60687),
        (1.55, d7, None),
        (-15.137, 1.1, 1.52542),
        (-2.831, 0.2, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, 0.5, None),  # 11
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
lens = build(table, epd=epd, angle=38.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
