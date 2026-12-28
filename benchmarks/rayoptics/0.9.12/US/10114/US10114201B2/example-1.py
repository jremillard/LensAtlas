"""US10114201B2/example-1: zoom lens, 12 elements, 4.299 to 24.475 mm, f/1.65 to 3.43. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22
    1: (4.2988, 1.64736, 63.4001, 34.1722, 1.6117, 2.583, 5.428672),
    2: (10.5259, 2.37791, None, 9.8509, 6.4025, 5.4532, 5.428821),
    3: (24.4754, 3.42659, None, 0.3, 14.3322, 11.9459, 5.428947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -5.54358e-05, -6.35007e-07, 1.51138e-08, -2.12751e-10, 0.0),
    11: (0.0, 6.10526e-05, -6.65229e-07, 1.4703e-08, -2.05051e-10, 0.0),
    19: (0.0, -1.05107e-03, 6.25946e-05, -2.24934e-06, 3.69404e-08, 0.0),
    20: (0.0, -1.25506e-03, 6.71008e-05, -2.70719e-06, 4.54076e-08, 1.0012e-10),
    21: (0.0, 7.90937e-05, -8.10335e-07, 1.05011e-07, -1.1984e-09, 0.0),
    22: (0.0, 1.46056e-04, -1.9484e-06, 1.33941e-07, -1.46093e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.6827, 1.4, (1.7725, 49.6)),  # 1
        (13.0034, 5.6854, None),
        (61.5375, 0.8, (1.83481, 42.7)),
        (24.3609, 3.4586, None),
        (-45.7578, 0.85, (1.48749, 70.4)),  # 5
        (18.9126, 3.8283, (1.92286, 20.9)),
        (246.3047, 2.3403, None),
        (-20.9343, 0.75, (1.83481, 42.7)),
        (-53.8408, d9, None),
        (15.7596, 4.9081, (1.55352, 71.4)),  # 10
        (-32.1023, 1.7275, None),
        (0.0, 1.1423, None),  # 12: stop
        (36.1728, 0.7, (1.834, 37.3)),
        (12.6231, 5.8093, (1.497, 81.6)),
        (-16.5087, 0.2, None),  # 15
        (22.0494, 3.5807, (1.59282, 68.6)),
        (-20.0167, 0.6, (1.834, 37.3)),
        (99.4693, d18, None),
        (49.0684, 0.8094, (1.684, 31.3)),
        (7.1221, d20, None),  # 20
        (22.4046, 3.1822, (1.81607, 24.1)),
        (-24.6144, d22, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
