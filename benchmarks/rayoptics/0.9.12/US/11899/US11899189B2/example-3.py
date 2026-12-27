"""US11899189B2/example-3: zoom lens, 19 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d36
    1: (72.0, 2.9, 11.5, 1.5, 56.704, 13.716, 2.0, 53.827673),
    2: (135.0, 2.9, None, 37.556, 20.648, 11.844, 3.872, 53.828546),
    3: (194.0, 2.9, None, 56.704, 1.5, 13.716, 2.0, 53.829169),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -1.2698e-06, -9.34669e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.356, 2.8, (1.953747, 32.32)),  # 1
        (93.018, 7.924, (1.49782, 82.57)),
        (1434.067, 0.2, None),
        (104.275, 7.345, (1.59319, 67.9)),
        (-12156.219, d5, None),  # 5
        (60.998, 2.4, (1.762, 40.11)),
        (33.455, 6.781, None),
        (-170.774, 1.8, (1.49782, 82.57)),
        (81.934, 0.1, None),
        (47.36, 4.035, (1.846663, 23.78)),  # 10
        (111.622, 12.34, None),
        (-65.553, 1.8, (1.59319, 67.9)),
        (-1952.577, d13, None),
        (0.0, 2.5, None),  # 14: stop
        (123.03, 3.035, (1.7725, 49.62)),  # 15
        (2330.078, 0.1, None),
        (51.25, 6.876, (1.49782, 82.57)),
        (-259.509, 3.112, None),
        (55.078, 2.4, (1.72825, 28.38)),
        (36.743, d20, None),  # 20
        (67.767, 6.37, (1.49782, 82.57)),
        (-51.825, 1.8, (1.64769, 33.72)),
        (-532.68, 0.1, None),
        (79.662, 3.972, (1.618, 63.34)),
        (-166.555, d25, None),  # 25
        (49.657, 1.8, (1.90366, 31.27)),
        (30.96, 5.571, None),
        (160.283, 4.0, (1.846663, 23.78)),
        (-52.297, 1.5, (1.744, 44.8)),
        (35.836, 6.845, None),  # 30
        (-74.563, 1.5, (1.60342, 38.03)),
        (108.157, 4.512, None),
        (-15102.398, 3.13, (1.816, 46.59)),
        (-89.747, 0.2, None),
        (50.592, 4.745, (1.59319, 67.9)),  # 35
        (1672.813, d36, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
