"""Zoom lens, 9 elements, 6.28 to 12.4 mm, f/2.04 to 2.89. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d21
    1: (0.628001, 14.1584, 3.87203, 0.990052),
    2: (0.82, 8.64853, 6.60367, 0.990051),
    3: (1.24, 2.54436, 12.57914, 0.990028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4464, -2.1841e-05, -1.9596e-07, 1.2263e-08, -4.5984e-10),
    8: (-0.3976, -0.00012475, 1.0008e-07, 0.0, 0.0),
    9: (-11.3826, 1.8613e-05, 7.5599e-07, 0.0, 0.0),
    15: (1.7379, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.0338, 1.5, 1.754),  # 1
        (5.9416, 5.2, None),
        (-28.1184, 1.0, 1.497),
        (22.102, 0.8, None),
        (17.1037, 2.3, 1.85026),  # 5
        (253.088, d6, None),
        (0.0, 0.5, None),
        (8.9736, 3.0, 1.58332),
        (-19.9349, 0.5, None),
        (21.6625, 3.2063, 1.603),  # 10
        (-55.703, 0.8, 1.79504),
        (7.3512, 1.0, None),
        (-34.8392, 2.1, 1.497),
        (-8.9814, d14, None),
        (17.9579, 3.5, 1.58332),  # 15
        (-27.1609, 1.0, 1.80809),
        (-86.6139, 2.43436, None),
        (0.0, 1.72, 1.5168),
        (0.0, 0.7071, None),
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
lens = build(table, epd=epd, angle=43.165)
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
