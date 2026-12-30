"""Zoom lens, 11 elements, 2.95 to 22.72 mm, f/1.44 to 3.99. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d10, d20, d22, d24
    1: (2.04861, 0.8, 41.2, 1.45, 3.2, 2.79702),
    2: (4.99615, 25.53, 6.43, 10.96, 3.73, 2.79203),
    3: (5.69424, 20.82, 1.1, 23.29, 1.44, 2.77525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -6.6747e-05, -1.10112e-06, 2.62703e-08, -4.90138e-10),
    13: (0.0, 0.000121543, -8.85126e-07, 2.2766e-08, -3.99041e-10),
    21: (0.0, -0.000166928, 7.24031e-06, -2.20615e-07, 1.04619e-08),
    22: (0.0, 9.89242e-05, 3.96707e-06, -8.34099e-08, 3.58727e-09),
}  # fmt: skip


def rows(d2, d10, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (26.749, 3.9, 1.63854),  # 1
        (33.767, d2, None),
        (24.714, 0.9, 2.001),
        (11.533, 5.54, None),
        (32.064, 0.7, 1.883),  # 5
        (11.142, 5.95, None),
        (-20.869, 0.7, 1.497),
        (53.368, 0.15, None),
        (27.321, 2.25, 1.95906),
        (578.026, d10, None),  # 10
        (0.0, 0.15, None),
        (9.995, 3.89, 1.4971),
        (-27.095, 0.15, None),
        (9.127, 0.5, 1.69895),
        (6.391, 0.38, None),  # 15
        (6.58, 2.02, 1.91082),
        (8.358, 1.16, None),
        (17.803, 0.45, 2.001),
        (5.574, 2.79, 1.497),
        (-24.123, d20, None),  # 20
        (-9.858, 2.7, 1.85135),
        (-8.589, d22, None),
        (0.0, 1.2, 1.51633),
        (0.0, d24, None),  # 24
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
lens = build(table, epd=epd, angle=13.8)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=7.97)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
