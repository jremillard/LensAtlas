"""US12282143B2/example-17: zoom lens, 15 elements, 18.548 to 74.191 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (18.548, 4.12, 40.7, 1.001, 28.231, 0.824, 21.327),
    2: (74.191, 4.12, None, 24.57, 4.662, 13.438, 8.713),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (22.548523, 0.0, 7.4734485e-05, 0.0, -2.1118336e-06, 0.0, 4.7319759e-08, 0.0, -7.9524193e-10, 0.0, 9.393489e-12, 0.0, -7.4102362e-14, 0.0, 3.6783833e-16, 0.0, -1.0327838e-18, 0.0, 1.2461383e-21),
    7: (-0.07804379, 0.0, 6.570582e-05, 0.0, -8.2922595e-07, 0.0, -8.0793996e-08, 0.0, 5.9315217e-09, 0.0, -2.005024e-10, 0.0, 3.9039118e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0255665, 7.901138e-07, 7.0520973e-06, -2.9961233e-05, 1.6385437e-05, -4.039317e-06, 2.4477993e-07, 9.0464563e-08, -1.6990822e-08, -2.4534913e-10, 3.0825088e-10, -2.3134201e-11, -7.8884947e-13, 1.6292002e-13, -5.4632706e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.0, 5.3950544e-05, -1.3977719e-05, 1.0144728e-05, -3.982888e-06, 8.7491995e-07, -8.8643972e-08, -2.9596556e-09, 2.0443076e-09, -2.8803981e-10, 2.5839721e-11, -1.8603752e-12, 9.7346637e-14, -2.4344642e-15, 0.0, 0.0, 0.0, 0.0),
    23: (-16.312876, 0.0, 5.9874785e-07, 0.0, -2.5118269e-07, 0.0, 9.6772388e-09, 0.0, -9.266304e-11, 0.0, -1.5910064e-12, 0.0, 4.8091291e-14, 0.0, -4.7819912e-16, 0.0, 2.1682041e-18, 0.0, -3.7741189e-21),
    24: (-0.01469647, 0.0, 1.8040619e-05, 0.0, 2.5314758e-07, 0.0, -1.740981e-08, 0.0, 6.4173328e-10, 0.0, -1.2426583e-11, 0.0, 1.3729067e-13, 0.0, -8.6371114e-16, 0.0, 2.8638107e-18, 0.0, -3.8577185e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.92605, 1.967, (1.92286, 20.89)),  # 1
        (52.93313, 5.49, (1.55397, 71.76)),
        (-6241.07385, 0.121, None),
        (43.2158, 3.397, (1.77535, 50.3)),
        (112.68323, d5, None),  # 5
        (272.25078, 1.0, (1.8061, 40.73)),
        (12.64274, 5.483, None),
        (-26.81246, 0.6, (1.77535, 50.3)),
        (51.24935, 0.326, None),
        (32.39229, 3.35, (1.85896, 22.73)),  # 10
        (-31.67442, 0.55, None),
        (-22.70869, 0.6, (1.9006, 36.5)),
        (-78.88377, d13, None),
        (0.0, 1.077, None),  # 14: stop
        (18.4323, 4.463, (1.49648, 81.26)),  # 15
        (-48.08359, 0.693, None),
        (29.94834, 0.888, (1.91082, 35.25)),
        (13.03948, 7.875, (1.53775, 74.7)),
        (-23.97609, d19, None),
        (-77.55727, 1.739, (1.89905, 26.83)),  # 20
        (-18.65333, 0.801, (1.77061, 50.94)),
        (23.21224, d22, None),
        (-182.22979, 6.321, (1.58313, 59.46)),
        (-17.00289, 0.698, None),
        (-20.30491, 0.801, (2.00069, 25.43)),  # 25
        (-51.97106, 0.286, None),
        (-170.66896, 3.523, (1.53172, 48.85)),
        (-30.3446, 20.0, None),
        (0.0, 2.85, (1.51633, 64.14)),
        (0.0, 6.684, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
