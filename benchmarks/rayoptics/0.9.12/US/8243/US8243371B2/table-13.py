"""US8243371B2/table-13: zoom lens, 11 elements, 3.6 to 72 mm, f/3.1 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (3.6, 3.1, 42.1, 0.42, 12.454, 2.5, 2.483, 0.512058),
    2: (20.0, 5.3, 8.1, 15.176, 4.451, 9.67, 5.55, 0.514924),
    3: (72.0, 6.1, 2.3, 24.018, 0.895, 13.979, 1.8, 0.52497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.517e-03, -3.547e-05, -5.185e-06, 0.0),
    12: (0.0, -1.097e-03, -3.62e-05, -3.924e-06, 0.0),
    14: (-1.0, -1.976e-04, 1.778e-04, -1.979e-05, 0.0),
    15: (0.0, 5.374e-04, 2.021e-04, -2.6e-05, 0.0),
    19: (0.0, 5.959e-04, 1.237e-04, -4.908e-06, 0.0),
    20: (0.0, 3.829e-03, -2.139e-04, 8.703e-06, -2.327e-07),
    21: (0.0, 2.736e-03, -2.646e-04, 5.801e-06, 0.0),
    22: (0.0, 1.607e-03, -3.303e-04, 1.924e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.187, 0.78, (2.001, 29.1)),  # 1
        (19.923, 0.509, None),
        (24.518, 1.902, (1.4586, 90.2)),
        (114.018, 0.1, None),
        (19.652, 2.349, (1.59282, 68.6)),  # 5
        (0.0, d6, None),
        (51.806, 0.55, (1.883, 40.8)),
        (6.191, 1.782, None),
        (-17.128, 0.55, (1.7725, 49.6)),
        (5.991, 0.1, None),  # 10
        (5.343, 1.2, (2.00178, 19.3)),
        (13.27, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (3.906, 1.36, (1.497, 81.6)),
        (-10.199, 0.1, None),  # 15
        (3.388, 1.187, (1.48749, 70.4)),
        (6.445, 0.5, (1.90366, 31.3)),
        (2.362, d18, None),
        (33.979, 2.061, (1.54358, 55.7)),
        (-6.373, 0.05, None),  # 20
        (-14.471, 0.55, (1.6355, 23.9)),
        (-119.14, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.64, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
