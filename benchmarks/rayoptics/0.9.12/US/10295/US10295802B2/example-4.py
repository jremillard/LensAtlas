"""US10295802B2/example-4: zoom lens, 14 elements, 3.92 to 55.482 mm, f/1.63 to 3.75. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d14, d19, d21, d26
    1: (3.92, 1.632, 44.15, 0.7, 12.834, 25.577, 20.45, 1.8, 10.0, 6.581455),
    2: (13.901, 2.5, None, 18.594, 4.127, 16.39, 3.847, 8.403, 20.0, 6.581782),
    3: (55.482, 3.75, None, 34.123, 3.688, 1.3, 1.196, 24.049, 7.005, 6.583389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.9204e-04, -4.6001e-06, 5.9027e-08, -4.6276e-10, 1.6492e-12),
    9: (0.0, 9.2635e-05, -5.03e-06, 5.7997e-08, -4.261e-10, 1.4426e-12),
    15: (0.0, -3.3191e-06, -2.7346e-07, 9.1363e-09, -1.539e-10, 9.515e-13),
    16: (0.0, 2.7388e-05, -3.7164e-07, 1.1596e-08, -1.9852e-10, 1.2889e-12),
    20: (0.0, 1.4804e-04, -6.9716e-06, 2.5556e-07, -5.1495e-09, 5.3645e-11),
    21: (0.0, 9.5164e-05, -9.0906e-06, 3.6881e-07, -8.4439e-09, 9.3371e-11),
    22: (0.0, 4.7318e-05, -1.5859e-06, 2.8805e-08, -4.3652e-10, 1.2135e-13),
    23: (0.0, 1.1433e-04, -2.1168e-06, 4.6215e-08, -8.8917e-10, 3.9636e-12),
}  # fmt: skip


def rows(d5, d11, d13, d14, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.12, 1.6, (1.92119, 23.96)),  # 1
        (32.5, 6.8, (1.51633, 64.14)),
        (433.69, 0.25, None),
        (37.024, 4.6, (1.91082, 35.25)),
        (159.34, d5, None),  # 5
        (800.0, 0.95, (1.788, 47.37)),
        (11.344, 5.429, None),
        (179.882, 0.8, (1.85135, 40.1)),
        (15.233, 5.797, None),
        (42.969, 2.7, (1.92286, 20.88)),  # 10
        (-104.967, d11, None),
        (-19.693, 0.6, (1.497, 81.54)),
        (-50.402, d13, None),
        (0.0, d14, None),  # 14: stop
        (20.587, 4.304, (1.8061, 40.88)),  # 15
        (-65.944, 4.329, None),
        (35.216, 0.65, (1.85478, 24.8)),
        (10.461, 5.15, (1.497, 81.54)),
        (-39.681, d19, None),
        (-21.773, 0.7, (1.58313, 59.38)),  # 20
        (17.472, d21, None),
        (17.764, 3.8, (1.58313, 59.38)),
        (-50.0, 3.8, None),
        (16.092, 0.6, (2.001, 29.13)),
        (8.4, 6.464, (1.55332, 71.68)),  # 25
        (-24.899, d26, None),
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
