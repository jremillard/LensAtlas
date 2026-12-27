"""US8964302B2/example-2: zoom lens, 9 elements, 3.831 to 18.394 mm, f/4.12 to 6.35. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d10, d11, d16, d18
    1: (3.831, 4.122, 45.2, 0.501, 7.743, 8.798, 1.369, 1.107),
    2: (9.803, 4.893, None, 4.366, 3.878, 3.478, 3.204, 4.592),
    3: (18.394, 6.346, None, 7.238, 1.007, 0.899, 5.264, 5.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.193e-04, -6.4148e-06, 3.43e-07, -7.1474e-09, 0.0),
    6: (0.0, 1.8562e-04, -5.0887e-06, 2.8382e-07, -5.9523e-09, 0.0),
    7: (0.0, -1.2476e-04, 4.1414e-05, -2.6727e-06, 2.6974e-08, 0.0),
    8: (0.0, -2.5315e-03, 1.149e-04, 2.9216e-06, -6.3305e-07, 0.0),
    9: (0.0, -1.8058e-03, 6.5818e-05, 4.954e-06, -5.6048e-09, 0.0),
    10: (0.0, -1.3992e-03, 7.2022e-05, 8.5678e-07, 3.4596e-07, 0.0),
    12: (0.0, -6.2311e-04, 1.3964e-05, -2.7245e-06, 1.4025e-07, 0.0),
    13: (0.0, 7.3328e-04, 1.0499e-05, -2.5966e-06, 1.5771e-07, 0.0),
    17: (0.0, 9.7391e-03, -1.5415e-03, 1.3351e-04, -3.9845e-06, 0.0),
    18: (0.0, 1.0258e-02, -1.5018e-03, 1.2555e-04, -3.5394e-06, 0.0),
    19: (0.0, 1.2664e-03, -7.658e-05, 2.8783e-06, -5.5512e-08, 2.4683e-12),
    20: (0.0, 2.12e-03, -1.1507e-04, 3.7223e-06, -6.4e-08, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (299.953, 0.45, (2.001, 29.13)),  # 1
        (9.356, 2.1, None),
        (0.0, 8.2, (1.92286, 20.88)),
        (0.0, 0.2, None),
        (11.797, 3.038, (1.61881, 63.85)),  # 5
        (-11.055, d6, None),
        (-16.484, 0.55, (1.8061, 40.88)),
        (4.847, 1.897, None),
        (7.817, 1.021, (2.10205, 16.77)),
        (13.465, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (6.252, 2.635, (1.4971, 81.56)),
        (-9.244, 3.869, None),
        (67.469, 0.4, (2.001, 29.13)),
        (4.556, 2.616, (1.497, 81.54)),  # 15
        (-10.06, d16, None),
        (-7.978, 0.5, (1.53071, 55.69)),
        (14.265, d18, None),
        (17.022, 2.8, (1.53071, 55.69)),
        (-8.363, 2.237, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
