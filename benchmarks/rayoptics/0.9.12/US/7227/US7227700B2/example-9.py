"""Zoom lens, 9 elements, 6.28 to 21 mm, f/2.68 to 5.15. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d7, d15, d22
    1: (0.628004, 15.89963, 11.03712, 8.5756, 0.989986),
    2: (1.15001, 0.34444, 11.03712, 17.05747, 0.989978),
    3: (2.10001, 0.3, 2.61574, 32.49381, 0.989972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6667, 1.4126e-05, 2.1795e-07, 5.1573e-11, 1.618e-12),
    9: (-1.0149, 1.6955e-06, -7.1764e-08, 3.0441e-09, -4.1977e-11),
    16: (0.2219, -4.7003e-06, -1.5328e-07, 1.0209e-08, -9.8141e-11),
}  # fmt: skip


def rows(d6, d7, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (33.26, 2.2, 1.754),  # 1
        (8.2752, 6.4, None),
        (-36.5301, 1.3, 1.497),
        (16.3217, 2.2, None),
        (21.407, 2.7, 1.85026),  # 5
        (372.1116, d6, None),
        (0.0, d7, None),
        (0.0, 0.5, None),
        (11.0529, 2.6, 1.58332),
        (-63.4954, 0.6, None),  # 10
        (18.0254, 5.1998, 1.762),
        (-46.1146, 0.9, 2.0033),
        (8.6064, 0.9, None),
        (29.3683, 2.2, 1.497),
        (-17.4089, d15, None),  # 15
        (15.4428, 3.9, 1.60602),
        (-51.213, 1.0, 1.84666),
        (452.1588, 1.2232, None),
        (0.0, 1.72, 1.5168),
        (0.0, 0.764, None),  # 20
        (0.0, 0.5, 1.5168),
        (0.0, d22, None),  # 22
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
lens = build(table, epd=epd, angle=43.65)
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
