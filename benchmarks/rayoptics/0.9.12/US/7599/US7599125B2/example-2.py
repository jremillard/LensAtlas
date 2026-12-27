"""US7599125B2/example-2: zoom lens, 11 elements, 5.09 to 17.66 mm, f/2.86 to 5.2. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d20, d22
    1: (5.09, 2.86, 41.47, 0.6, 8.98, 7.47, 2.91, 2.82),
    2: (9.48, 3.54, None, 6.0, 3.56, 5.18, 5.23, 2.8),
    3: (17.66, 5.2, None, 9.01, 0.6, 1.0, 9.61, 2.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.89429e-05, 9.66816e-07, 5.12267e-09, -3.89395e-14),
    7: (0.0, -2.04092e-05, 8.7699e-07, 1.84486e-08, -3.23636e-10),
    8: (0.0, 5.75214e-04, -3.12455e-05, 1.54493e-06, -3.04544e-08),
    9: (0.0, 4.49623e-04, -3.71061e-05, 2.28224e-06, -5.38299e-08),
    14: (0.0, -8.38654e-04, -1.48378e-09, -1.51482e-06, -4.12714e-08),
    15: (0.0, -1.67551e-04, 1.12879e-05, -2.65748e-06, 2.14781e-08),
    22: (0.0, -2.17795e-04, 8.27428e-06, -2.32055e-07, 2.99343e-11),
}  # fmt: skip


def rows(d7, d12, d13, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.925, 0.5, (2.00069, 25.46)),  # 1
        (9.3, 2.4, None),
        (0.0, 8.2, (1.90366, 31.31)),
        (0.0, 1.0, (1.90366, 31.31)),
        (-277.51, 0.15, None),  # 5
        (26.733, 2.4, (1.77377, 47.17)),
        (-14.521, d7, None),
        (-11.71, 0.8, (1.83481, 42.71)),
        (36.351, 0.35, None),
        (180.299, 1.9, (1.92286, 20.88)),  # 10
        (-14.153, 0.6, (1.883, 40.76)),
        (-225.703, d12, None),
        (0.0, d13, None),  # 13: stop
        (8.244, 2.83, (1.497, 81.54)),
        (-13.762, 0.15, None),  # 15
        (46.334, 2.69, (1.497, 81.54)),
        (-13.419, 0.15, None),
        (9.128, 2.98, (1.497, 81.54)),
        (-27.839, 0.55, (2.00069, 25.46)),
        (4.439, d20, None),  # 20
        (27.202, 1.7, (1.80486, 24.73)),
        (-26.164, d22, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
