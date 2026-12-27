"""US8064144B2/table-10: zoom lens, 11 elements, 4.667 to 89.839 mm, f/2.92 to 4.75. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.6667, 2.91703, 39.042, 0.6, 28.5134, 5.0635, 6.731, 0.880783),
    2: (30.0051, 3.53914, None, 24.2513, 4.2216, 2.2496, 13.0677, 0.878662),
    3: (89.839, 4.75267, None, 32.4604, 2.188, 20.6447, 3.4617, 0.906027),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.26403e-05, -3.24464e-07, 5.16296e-09, -7.88014e-11),
    16: (0.0, -2.12912e-04, -1.22648e-06, -2.48503e-07, 6.2035e-09),
    19: (0.0, -8.34287e-05, 2.95627e-06, -6.11855e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.82438, 1.15, (2.2, 24)),  # 1
        (31.02039, 5.279, (1.497, 81.6)),
        (658.4495, 0.15, None),
        (28.52422, 3.6159, (1.75034, 48.7)),
        (68.4896, d5, None),  # 5
        (29.56473, 0.7, (2, 40)),
        (8.61895, 3.9087, None),
        (-51.68615, 0.8, (2, 40)),
        (11.64585, 1.1186, None),
        (14.4052, 1.9973, (1.99537, 20.7)),  # 10
        (499.61576, 0.3, None),
        (0.0, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.59978, 1.7489, (1.74441, 49.9)),
        (227.60274, 0.7949, None),  # 15
        (10.68361, 2.2013, (1.7672, 46)),
        (-8.54791, 0.5274, (1.80467, 31.9)),
        (5.91886, d18, None),
        (13.4702, 2.5, (1.49264, 69.8)),
        (-13.34321, 0.45, (1.8385, 24)),  # 20
        (-19.19175, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
