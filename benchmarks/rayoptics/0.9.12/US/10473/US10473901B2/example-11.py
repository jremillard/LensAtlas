"""US10473901B2/example-11: zoom lens, 20 elements, 24.77 to 67.85 mm, f/2.9 to 2.91. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d27, d34, d37
    1: (24.77, 2.9, 42.2, 48.868, 0.8, 20.646, 1.574, 43.417),
    2: (47.53, 2.9, None, 12.444, 16.872, 10.368, 11.401, 43.503),
    3: (67.85, 2.91, None, 1.8, 28.207, 1.9, 21.26, 43.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0597, 2.62042e-06, 7.82559e-10, 9.78767e-14, 4.33213e-16),
    10: (-0.4718, 6.32647e-08, 1.88164e-10, 0.0, 0.0),
    24: (-7.7485, 4.82591e-07, 2.86667e-10, 0.0, 0.0),
    34: (-17.7545, 1.36811e-06, 3.39381e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d18, d27, d34, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (169.82392, 2.88, (1.74389, 49.5)),  # 1
        (28.0, 13.823, None),
        (-277.92141, 2.1, (1.6968, 55.5)),
        (89.4813, 0.972, None),
        (57.5313, 5.977, (1.90366, 31.3)),  # 5
        (288.2472, 2.0, (1.60311, 60.7)),
        (89.16103, d7, None),
        (97.98839, 2.906, (1.62041, 60.3)),
        (988.16122, 0.87, None),
        (52.75776, 3.799, (1.6968, 55.5)),  # 10
        (185.81817, 3.941, None),
        (244.48174, 1.45, (1.74077, 27.7)),
        (42.81836, 2.225, None),
        (81.99098, 3.91, (1.741, 52.8)),
        (-359.52152, 7.185, None),  # 15
        (56.22525, 1.45, (1.85, 25.5)),
        (41.20061, 6.609, (1.755, 52.3)),
        (-333.94984, d18, None),
        (0.0, 1.488, None),  # 19: stop
        (-133.09742, 1.2, (1.816, 46.6)),  # 20
        (40.8039, 0.998, None),
        (48.84393, 2.545, (1.902, 25.3)),
        (197.19167, 1.827, None),
        (-159.18908, 1.2, (1.7, 55)),
        (46.35402, 0.845, None),  # 25
        (47.53111, 2.169, (1.902, 25.3)),
        (92.34748, d27, None),
        (59.48521, 4.431, (1.59319, 67.9)),
        (-192.71174, 0.1, None),
        (-6013.3341, 3.364, (1.59319, 67.9)),  # 30
        (-71.43167, 0.2, None),
        (5300.1403, 1.404, (1.90366, 31.3)),
        (31.44019, 7.197, (1.59319, 67.9)),
        (-117.32485, d34, None),
        (57.67894, 3.814, (1.7, 56)),  # 35
        (263.45851, 0.763, (1.7725, 49.6)),
        (84.0, d37, None),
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
