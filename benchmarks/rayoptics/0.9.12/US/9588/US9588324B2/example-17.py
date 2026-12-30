"""Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d7, d10, d18, d22
    1: (6.88889, 0.5, 4.8, 11.93, 7.1, 0.5),
    2: (9.52727, 8.21, 6.33, 4.88, 4.7, 7.86),
    3: (14.7562, 12.96, 4.8, 0.85, 1.0, 20.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 2.21273e-05, -2.85973e-08, 1.08543e-11),
    5: (0.0, -6.17294e-06, 8.78619e-08, 0.0),
    8: (0.0, 7.7479e-06, 3.81038e-08, 0.0),
    12: (0.0, -9.99971e-06, 6.1821e-09, 5.25518e-11),
    13: (0.0, 2.65402e-05, -2.45205e-08, 0.0),
    17: (0.0, -4.85902e-05, -2.59755e-07, 0.0),
    18: (0.0, 8.54609e-05, -2.67967e-07, 4.65433e-09),
    22: (0.0, -2.71331e-05, 1.85901e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d10, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (38.618, 1.2, 1.92286),  # 1
        (29.205, 6.45, 1.72916),
        (205.845, d3, None),
        (-778.609, 0.7, 1.85135),
        (13.624, 5.55, None),  # 5
        (52.0, 1.8, 1.94595),
        (107.069, d7, None),
        (-15.232, 0.7, 1.7432),
        (-339.259, 1.68, 1.92286),
        (-32.126, d10, None),  # 10
        (0.0, 1.2, None),
        (16.916, 6.63, 1.7432),
        (-70.558, 3.78, None),
        (31.517, 5.73, 1.61772),
        (-13.89, 0.7, 1.92286),  # 15
        (47.878, 1.13, None),
        (63.683, 5.3, 1.53071),
        (-17.946, d18, None),
        (-69.75, 3.01, 1.92286),
        (-21.079, 1.48, None),  # 20
        (-18.252, 0.8, 1.85135),
        (183.245, d22, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),  # 24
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
lens = build(table, epd=epd, angle=45.89)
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
