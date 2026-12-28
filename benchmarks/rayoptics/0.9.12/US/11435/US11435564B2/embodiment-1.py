"""US11435564B2/embodiment-1: zoom lens, 25 elements, 13.5 to 65 mm, f/2.7 to 3.07. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d18, d24, d27, d30
    1: (13.5, 2.7, 47.63, 0.7, 24.62, 15.48, 18.05),
    2: (30.0, 2.7, 26.26, 31.9, 4.81, 13.66, 8.47),
    3: (65.0, 3.07, 12.83, 50.48, 5.57, 1.3, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.75294e-06, -1.21616e-09, 6.86055e-13, -4.4885e-16, 2.6574e-19, -9.69561e-23, 1.48551e-26),
    10: (0.0, 1.60603e-06, -1.75171e-10, 1.76979e-13, -1.53798e-16, 5.27295e-20, 0.0, 0.0),
    19: (0.0, 2.11133e-06, -4.61442e-09, 1.68496e-11, -4.54176e-14, 3.79218e-17, 0.0, 0.0),
    29: (0.0, -5.63317e-06, 1.06652e-09, -1.13406e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d18, d24, d27, d30):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (10000.0, 2.58, (1.7725, 49.6)),  # 1
        (35.148, 16.32, None),
        (158.903, 1.65, (1.6968, 55.5)),
        (51.485, 18.21, None),
        (-50.951, 1.65, (1.64, 60.1)),  # 5
        (-88.454, 0.2, None),
        (321.453, 6.56, (1.89286, 20.4)),
        (-163.85, 1.5, None),
        (101.588, 9.41, (1.53775, 74.7)),
        (-187.587, 7.07, None),  # 10
        (811.45, 16.39, (1.497, 81.5)),
        (-45.808, 2.0, (1.834, 37.2)),
        (-58.177, 0.2, None),
        (137.741, 1.84, (1.85478, 24.8)),
        (45.386, 11.27, (1.497, 81.5)),  # 15
        (-2711.283, 0.88, None),
        (381.985, 5.72, (1.76385, 48.5)),
        (-130.116, d18, None),
        (-186.475, 1.2, (1.76385, 48.5)),
        (45.723, 3.98, None),  # 20
        (-129.701, 0.83, (1.53775, 74.7)),
        (125.803, 3.48, (1.85478, 24.8)),
        (-69.23, 0.83, (1.76385, 48.5)),
        (127.983, d24, None),
        (-58.052, 0.83, (1.883, 40.8)),  # 25
        (53.242, 2.08, (1.92286, 18.9)),
        (234.394, d27, None),
        (0.0, 1.0, None),  # 28: stop
        (38.066, 4.04, (1.6968, 55.5)),
        (-8460.106, d30, None),  # 30
        (79.557, 1.11, (2.00069, 25.5)),
        (33.79, 5.95, (1.51633, 64.1)),
        (-70.61, 35.0, None),
        (56.081, 6.76, (1.51633, 64.1)),
        (-45.123, 0.37, None),  # 35
        (1063.083, 4.82, (1.95906, 17.5)),
        (-37.583, 0.83, (1.9165, 31.6)),
        (851.505, 0.5, None),
        (78.955, 6.81, (1.43875, 94.7)),
        (-26.31, 0.92, (2.0033, 28.3)),  # 40
        (47.275, 0.65, None),
        (35.926, 5.52, (1.58913, 61.1)),
        (-110.811, 39.0, None),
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
