"""US11137586B2/embodiment-4: zoom lens, 28 elements, 8 to 799.99 mm, f/1.75 to 4.16. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d12, d19, d25, d28
    1: (8.0, 1.75, 34.51, 3.49, 285.83, 5.48, 3.1),
    2: (100.0, 1.75, 3.15, 159.38, 97.08, 6.15, 35.29),
    3: (799.99, 4.16, 0.39, 192.9, 4.0, 20.79, 80.22),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (-2.0, -4.02893e-07, 3.04442e-06, 6.26697e-08, -2.65777e-08, 4.15404e-09, -3.20442e-10, 6.07014e-12, 9.24029e-13, -8.37999e-14, 3.25049e-15, -7.23493e-17, 1.48023e-18, -3.84154e-20, 5.3277e-22),
    21: (10.4683, 2.48858e-07, 5.83804e-07, 5.83645e-09, -2.51358e-10, 2.40296e-12, 1.09404e-13, -3.8573e-15, 6.88754e-17, 1.04867e-18, -6.60352e-20, -5.60653e-22, 4.72282e-23, -3.36579e-25, -2.46015e-27),
    26: (-0.021301, 3.63917e-07, -2.16344e-07, 1.58236e-08, -1.02471e-09, 2.85283e-11, -1.44726e-13, -1.62628e-14, 3.09243e-16, 1.42445e-17, -5.03381e-19, -2.4649e-21, 1.26284e-22, 4.10158e-24, -8.6042e-26),
}  # fmt: skip


def rows(d12, d19, d25, d28):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1710.45126, 6.0, (1.882997, 40.76)),  # 1
        (343.28451, 1.4, None),
        (340.76308, 22.84373, (1.43387, 95.1)),
        (-1189.30874, 0.2, None),
        (501.84555, 18.22586, (1.496999, 81.54)),  # 5
        (-1020.91117, 23.39842, None),
        (409.35773, 18.74443, (1.43387, 95.1)),
        (-1760.91683, 0.25, None),
        (292.43169, 15.9191, (1.43387, 95.1)),
        (1197.32133, 1.49822, None),  # 10
        (200.86305, 15.41334, (1.53775, 74.7)),
        (428.48964, d12, None),
        (-313.13253, 2.2, (2.0033, 28.27)),
        (33.71915, 12.26576, None),
        (-41.16057, 1.45, (1.83481, 42.74)),  # 15
        (62.17773, 8.91591, (1.92286, 18.9)),
        (-62.384, 5.38582, None),
        (-30.98396, 2.0, (1.882997, 40.76)),
        (-37.6409, d19, None),
        (95.39226, 13.72373, (1.696797, 55.53)),  # 20
        (-358.40886, 8.01605, None),
        (411.33331, 13.04458, (1.43875, 94.66)),
        (-106.61916, 0.48432, None),
        (209.83014, 2.6, (1.85478, 24.8)),
        (78.79437, d25, None),  # 25
        (69.63884, 2.5, (1.85478, 24.8)),
        (57.06993, 15.42195, (1.496999, 81.54)),
        (-234.08629, d28, None),
        (0.0, 4.94237, None),  # 29: stop
        (-145.7108, 1.4, (1.882997, 40.76)),  # 30
        (41.09812, 1.17793, None),
        (37.22361, 3.44445, (1.92286, 18.9)),
        (75.65657, 5.48487, None),
        (-43.90762, 1.7, (1.816, 46.62)),
        (-47.59024, 7.24906, None),  # 35
        (175.43181, 1.5, (1.804, 46.53)),
        (31.052, 4.24489, (1.84666, 23.87)),
        (94.50727, 5.01959, None),
        (-39.73416, 1.5, (1.8919, 37.13)),
        (93.10685, 7.93711, (1.51633, 64.14)),  # 40
        (-29.16696, 12.88024, None),
        (68.50752, 6.68142, (1.517417, 52.43)),
        (-65.55175, 1.39995, None),
        (-107.65742, 1.5, (1.882997, 40.76)),
        (34.89816, 7.55137, (1.48749, 70.23)),  # 45
        (-102.98421, 0.2, None),
        (87.3651, 7.8653, (1.517417, 52.43)),
        (-35.22935, 1.5, (1.882997, 40.76)),
        (-100.50763, 0.2, None),
        (83.96779, 6.68159, (1.539956, 59.46)),  # 50
        (-53.21268, 10.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),
        (0.0, 13.29, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
