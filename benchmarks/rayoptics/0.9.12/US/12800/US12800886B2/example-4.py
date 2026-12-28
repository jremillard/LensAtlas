"""US12800886B2/example-4: zoom lens, 28 elements, 16.5 to 45 mm, f/2.75 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d18, d27, d29, d35
    1: (16.5, 2.75, 52.67, 0.2, 2.0, 23.02, 28.44),
    2: (22.43, 2.74, 43.97, 19.79, 1.84, 18.78, 13.25),
    3: (45.0, 2.77, 25.68, 49.19, 1.61, 0.2, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 1.2135e-05, -1.99552e-08, 3.37079e-11, -4.48716e-14, 4.39832e-17, -2.99515e-20, 1.33049e-23, -3.44636e-27, 3.94087e-31),
    3: (0.0, -1.09431e-05, 4.70382e-09, -1.54386e-12, -1.93669e-14, 6.27322e-17, -1.14572e-19, 1.2727e-22, -7.87089e-26, 2.02484e-29),
    13: (0.0, 9.20115e-07, -1.11586e-09, 8.17021e-12, -3.66809e-14, 1.04629e-16, -1.8935e-19, 2.08229e-22, -1.26362e-25, 3.23875e-29),
    31: (0.0, -1.28333e-06, -1.91066e-09, 2.52806e-11, -1.34916e-13, -1.4116e-16, 5.94365e-18, -3.14443e-20, 7.12585e-23, -6.11458e-26),
}  # fmt: skip


def rows(d18, d27, d29, d35):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-444.176, 2.4, (1.801, 35)),  # 1
        (43.777, 11.69, None),
        (36.086, 1.8, (1.90366, 31.3)),
        (30.593, 13.59, None),
        (404.168, 1.65, (1.90366, 31.3)),  # 5
        (55.901, 9.87, None),
        (-70.923, 1.66, (1.48749, 70.2)),
        (72.406, 9.73, (1.80518, 25.5)),
        (-327.068, 2.67, None),
        (164.678, 7.64, (1.738, 32.3)),  # 10
        (-225.402, 1.24, None),
        (182.121, 6.41, (1.43875, 94.9)),
        (-275.332, 1.19, None),
        (164.419, 1.74, (1.84666, 23.8)),
        (55.949, 16.44, (1.43875, 94.9)),  # 15
        (-72.396, 0.6, None),
        (323.358, 9.97, (1.52841, 76.5)),
        (-69.307, d18, None),
        (88.263, 1.0, (1.59282, 68.6)),
        (31.954, 4.22, None),  # 20
        (-1142.816, 1.0, (1.72916, 54.7)),
        (43.019, 2.67, None),
        (39.842, 5.61, (1.72825, 28.5)),
        (-90.784, 1.0, (1.713, 53.9)),
        (579.762, 2.2, None),  # 25
        (-57.618, 1.0, (1.91082, 35.2)),
        (129.891, d27, None),
        (146.603, 2.71, (1.497, 81.5)),
        (-143.508, d29, None),
        (0.0, 5.31, None),  # 30: stop
        (56.511, 6.08, (1.72047, 34.7)),
        (-62.82, 0.2, None),
        (-149.624, 4.78, (1.51633, 64.1)),
        (-32.589, 1.2, (1.804, 46.5)),
        (276.298, d35, None),  # 35
        (-124.952, 2.11, (1.59282, 68.6)),
        (-65.314, 0.2, None),
        (43.65, 1.27, (1.5927, 35.3)),
        (32.43, 8.28, (1.497, 81.5)),
        (-96.477, 11.34, None),  # 40
        (68.905, 6.07, (1.53775, 74.7)),
        (-42.512, 1.17, (1.95375, 32.3)),
        (34.421, 1.23, None),
        (38.129, 10.03, (1.497, 81.5)),
        (-29.669, 1.0, (1.717, 47.9)),  # 45
        (-95.177, 0.2, None),
        (70.065, 1.1, (1.91082, 35.2)),
        (28.894, 6.88, (1.68893, 31.1)),
        (850.653, 0.69, None),
        (0.0, 2.62, (1.5168, 64.2)),  # 50
        (0.0, 40.64, None),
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
