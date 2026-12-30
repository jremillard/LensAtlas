"""Zoom lens, 14 elements, 14.26 to 99.06 mm, f/3.6 to 5.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d20, d25, d27
    1: (3.96111, 2.178, 26.288, 2.387, 3.661, 13.5, 1.069015),
    2: (7.516, 13.391, 9.032, 4.195, 8.061, 17.688, 1.148575),
    3: (18.0109, 29.559, 2.379, 14.395, 2.0, 13.688, 0.96633),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 2.0212e-05, 4.4038e-07, 1.2928e-08),
    14: (0.0, 9.602e-05, 7.0304e-07, 1.656e-08),
    18: (0.0, -8.8546e-05, 2.7168e-08, 0.0),
    20: (0.0, -5.0144e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (55.068, 1.2, 1.8467),  # 1
        (35.333, 5.32, 1.497),
        (482.141, 0.1, None),
        (39.209, 4.129, 1.6968),
        (183.047, d5, None),  # 5
        (-6788.303, 0.8, 1.883),
        (10.292, 4.753, None),
        (-34.335, 0.8, 1.883),
        (32.325, 0.1, None),
        (21.895, 2.847, 1.9229),  # 10
        (-104.275, d11, None),
        (0.0, 0.1, None),
        (15.819, 4.124, 1.7308),
        (-50.999, 2.696, None),
        (-38.375, 0.8, 1.9037),  # 15
        (13.826, 6.345, 1.497),
        (-12.402, d17, None),
        (224178.55, 4.2, 1.5831),
        (-33.203, 2.0, 1.882),
        (-34.848, d20, None),  # 20
        (-45.157, 0.8, 1.883),
        (24.457, 0.963, 1.497),
        (23.855, 1.604, None),
        (28.021, 3.034, 1.6541),
        (-101.53, d25, None),  # 25
        (0.0, 4.2, 1.5168),
        (0.0, d27, None),  # 27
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
lens = build(table, epd=epd, angle=37.184)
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
