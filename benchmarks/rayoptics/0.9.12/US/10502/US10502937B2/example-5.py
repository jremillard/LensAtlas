"""US10502937B2/example-5: zoom lens, 13 elements, 3.65 to 52.666 mm, f/1.63 to 4.55. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.65, 1.632, 48.85, 0.603, 37.203, 24.545, 1.891, 7.444, 3.501239),
    2: (12.992, 2.7, None, 21.952, 15.854, 10.467, 6.392, 17.021, 3.501674),
    3: (52.666, 4.55, None, 36.81, 0.996, 1.276, 25.644, 6.96, 3.498945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.1442e-04, -6.7628e-06, 7.8379e-08, -4.3245e-10, 8.9576e-13),
    9: (0.0, 2.1161e-05, -6.7283e-06, 8.0061e-08, -3.6146e-10, 1.3238e-13),
    13: (0.0, -1.9429e-05, 2.5853e-07, -3.0991e-09, 1.5612e-11, 0.0),
    14: (0.0, 1.8155e-05, 3.4291e-07, -4.9516e-09, 2.7105e-11, 0.0),
    18: (0.0, 2.6163e-04, -8.5542e-06, 9.0393e-08, 3.4898e-10, 0.0),
    19: (0.0, 2.2932e-04, -8.2385e-06, 1.3535e-09, 2.2109e-09, 0.0),
    20: (0.0, -4.4389e-06, 4.293e-07, -3.0414e-08, 4.359e-10, 0.0),
    21: (0.0, 3.645e-04, -2.4905e-06, -9.7499e-10, 4.6858e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (199.306, 1.399, (1.8, 29.84)),  # 1
        (32.031, 9.078, (1.497, 81.54)),
        (851.036, 0.142, None),
        (41.945, 5.484, (1.883, 40.76)),
        (447.322, d5, None),  # 5
        (379.186, 0.804, (1.72916, 54.68)),
        (10.43, 6.056, None),
        (-47.652, 0.7, (1.85135, 40.1)),
        (13.546, 2.67, None),
        (41.658, 3.435, (2.00069, 25.46)),  # 10
        (-59.189, d11, None),
        (0.0, d12, None),  # 12: stop
        (16.453, 3.782, (1.8061, 40.88)),
        (-327.73, 3.188, None),
        (29.515, 0.548, (2.0033, 28.27)),  # 15
        (9.664, 7.671, (1.59282, 68.63)),
        (-35.054, d17, None),
        (-90.511, 0.579, (1.59201, 67.02)),
        (10.214, d19, None),
        (10.59, 5.579, (1.497, 81.54)),  # 20
        (-23.498, 0.485, None),
        (292.471, 0.78, (2.0033, 28.27)),
        (8.983, 5.674, (1.755, 52.32)),
        (-18.709, 1.124, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
