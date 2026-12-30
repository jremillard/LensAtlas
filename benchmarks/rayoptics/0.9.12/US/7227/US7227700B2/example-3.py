"""Zoom lens, 10 elements, 6.28 to 21 mm, f/2.68 to 5.14. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d7, d16, d23
    1: (0.628002, 15.89963, 11.0, 8.79701, 0.989967),
    2: (1.15, 0.34444, 11.0, 17.27888, 0.989909),
    3: (2.10001, 0.3, 2.57862, 32.71522, 0.989757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6667, 1.4126e-05, 2.1795e-07, 5.1573e-11, 1.618e-12),
    9: (-0.6167, 1.6955e-06, 1.45e-07, 5.8632e-09, -4.1977e-11),
    17: (0.2219, -4.7003e-06, -1.5328e-07, 1.0209e-08, -9.8141e-11),
}  # fmt: skip


def rows(d6, d7, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.26, 2.2, 1.754),  # 1
        (8.2752, 6.4, None),
        (-36.5301, 1.3, 1.497),
        (16.3217, 2.2, None),
        (21.407, 2.7, 1.85026),  # 5
        (372.1116, d6, None),
        (0.0, d7, None),
        (0.0, 0.5, None),
        (10.2651, 2.6, 1.58332),
        (-74.0767, 0.6, None),  # 10
        (11.283, 3.0, 1.65844),
        (-13.817, 0.9, 1.8044),
        (7.5054, 0.9, None),
        (30.6648, 0.9, 1.72342),
        (8.3512, 2.6, 1.497),  # 15
        (-19.1954, d16, None),
        (15.4428, 3.9, 1.60602),
        (-51.213, 1.0, 1.84666),
        (452.1588, 1.2232, None),
        (0.0, 1.72, 1.5168),  # 20
        (0.0, 0.764, None),
        (0.0, 0.5, 1.5168),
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
lens = build(table, epd=epd, angle=43.645)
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
