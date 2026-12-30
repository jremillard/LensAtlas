"""Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.62 to 6.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d15, d21
    1: (0.432995, 13.3448, 4.118, 0.472145),
    2: (0.859992, 4.8198, 9.1606, 0.471932),
    3: (1.71902, 0.5, 19.3049, 0.470986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7819, 0.00025254, 6.6575e-06, -9.0428e-08, 2.6286e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.0698, 1.0, 1.8208),  # 1
        (4.7248, 3.9, None),
        (-52.2455, 0.8, 1.48749),
        (35.0145, 0.1, None),
        (12.6646, 1.6, 1.8081),  # 5
        (46.555, d6, None),
        (6.1049, 1.5, 1.80139),
        (268.1873, 0.55, None),
        (0.0, -0.45, None),
        (5.2707, 1.8, 1.713),  # 10
        (-235.2793, 0.4, 2.0033),
        (3.5802, 0.45, None),
        (7.2055, 0.4, 1.883),
        (3.4704, 1.65, 1.51823),
        (-29.3357, d15, None),  # 15
        (19.4359, 1.65, 1.603),
        (-28.8169, 1.3773, None),
        (0.0, 0.25, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
lens = build(table, epd=epd, angle=43.92)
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
