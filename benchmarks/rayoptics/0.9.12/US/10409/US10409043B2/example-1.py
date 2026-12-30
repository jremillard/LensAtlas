"""Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d3, d12, d25, d27
    1: (5.16667, 1.2, 21.4, 5.2, 9.8),
    2: (7.64, 13.4, 5.4, 8.94, 15.0),
    3: (10.0345, 23.6, 1.5, 16.23, 14.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.41073e-05, -1.57931e-07, 4.69697e-10, -7.44801e-13),
    12: (0.0, -1.2035e-05, -8.15569e-08, 3.91594e-10, -3.58987e-12),
    14: (0.0, -3.13883e-06, -1.57686e-08, -1.08799e-09, 0.0),
    15: (0.0, 5.6346e-05, 4.7052e-09, 0.0, 0.0),
    22: (0.0, -1.4139e-05, -4.37524e-07, 0.0, 0.0),
    23: (0.0, -5.50201e-07, -4.06545e-07, -1.23018e-09, 1.33941e-11),
    26: (0.0, 4.04787e-06, -4.49391e-08, 2.9765e-10, 0.0),
}  # fmt: skip


def rows(d3, d12, d25, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (52.52, 1.6, 1.94595),  # 1
        (38.097, 6.31, 1.804),
        (299.948, d3, None),
        (4632.762, 0.2, 1.56093),
        (105.387, 1.51, 1.883),  # 5
        (11.7, 6.42, None),
        (-78.778, 4.04, 1.72916),
        (44.775, 3.44, 1.84666),
        (-31.132, 1.04, None),
        (-18.713, 2.38, 1.69895),  # 10
        (-13.113, 0.9, 1.85135),
        (-35.882, d12, None),
        (0.0, 0.8, None),
        (21.574, 3.26, 1.55332),
        (-59.84, 0.3, None),  # 15
        (35.781, 4.78, 1.84666),
        (-14.139, 0.8, 1.72825),
        (24.505, 2.16, None),
        (-28.756, 1.5, 1.80809),
        (24.289, 4.3, 1.49782),  # 20
        (-14.921, 0.5, None),
        (24.289, 2.68, 1.4971),
        (-70.0, 1.5, None),
        (34.328, 0.8, 1.49782),
        (16.185, d25, None),  # 25
        (28.15, 2.21, 1.4971),
        (254.991, d27, None),
        (0.0, 0.5, 1.5168),
        (0.0, 1.11, None),
        (0.0, 1.59, 1.5168),  # 30
        (0.0, 0.3, None),
        (0.0, 0.7, 1.5168),
        (0.0, 0.7, None),  # 33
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
lens = build(table, epd=epd, angle=42.55)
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
