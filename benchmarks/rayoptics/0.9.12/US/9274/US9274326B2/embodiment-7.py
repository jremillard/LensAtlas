"""US9274326B2/embodiment-7: zoom lens, 9 elements, 2.83 to 13.294 mm, f/3.24 to 6.92. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (2.8298, 3.24216, 45.0, 12.8191, 2.7187, 2.1447, 0.497997),
    2: (4.9875, 3.95272, None, 5.8542, 2.31, 5.0249, 0.518779),
    3: (13.2939, 6.92235, None, 0.3294, 2.7119, 14.6412, 0.536174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.49894e-04, 1.23235e-05, -5.78567e-07, 4.07779e-09, 0.0),
    4: (0.0, -1.42362e-03, 1.49001e-04, -5.61791e-06, 1.73032e-08, 0.0),
    5: (0.0, -1.5837e-03, 1.21149e-04, -4.98031e-06, 4.13875e-08, 0.0),
    6: (0.0, -1.06591e-03, 8.30821e-05, -4.54885e-06, 7.3488e-08, 0.0),
    10: (0.0, -1.31726e-03, -7.10412e-05, 1.62552e-05, -5.90765e-06, 0.0),
    15: (0.0, -3.32712e-03, -7.90057e-05, -2.39575e-05, 1.51085e-06, 7.27418e-08),
    16: (0.0, -2.89379e-03, -4.33422e-05, -1.45232e-05, 8.65554e-07, 4.64075e-08),
    17: (0.0, -3.67181e-03, 9.35482e-06, 7.72944e-06, -6.92056e-07, 0.0),
    18: (0.0, -3.04844e-03, 9.39632e-05, -3.14207e-06, -1.52038e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.607, 0.3, (1.883, 40.8)),  # 1
        (6.9093, 4.4379, None),
        (37.0951, 0.3, (1.8047, 41)),
        (5.6839, 0.8589, None),
        (6.0507, 1.7134, (2.00272, 19.3)),  # 5
        (8.9292, d6, None),
        (4.7284, 1.0775, (1.883, 40.8)),
        (20.658, 0.45, None),
        (0.0, 0.45, None),  # 9: stop
        (6.2039, 1.1717, (1.684, 31.3)),  # 10
        (-7.8017, 0.3, (2.00069, 25.5)),
        (3.4276, 0.102, None),
        (3.7431, 1.3158, (1.497, 81.6)),
        (-11.7563, d14, None),
        (-53.0899, 0.9862, (2.00272, 19.3)),  # 15
        (-17.9445, d16, None),
        (-12.8538, 0.3, (2.00272, 19.3)),
        (-40.4612, 0.5, None),
        (0.0, 0.58, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
