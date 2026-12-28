"""US12742951B2/example-2: zoom lens, 29 elements, 15.89 to 117.7 mm, f/2.72 to 3.65. RayOptics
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
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d34
    1: (15.89, 2.72, 42.97, 1.15, 30.48, 16.7, 4.0),
    2: (44.17, 2.72, 18.52, 30.49, 1.53, 18.81, 1.5),
    3: (117.7, 3.65, 7.17, 44.98, 2.55, 0.8, 4.0),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (2817960.0, -2.01854e-06, 1.0336e-06, -2.91974e-08, 2.22616e-09, -1.31926e-10, 6.64699e-12, -2.69845e-13, 8.25635e-15, -1.52534e-16, -1.29115e-19, 8.27334e-20, -1.86052e-21, 1.72123e-23, -5.67531e-26),
    8: (0.155912, -2.72967e-07, 8.28256e-07, -7.75448e-10, 1.4676e-10, -4.77605e-12, -4.25985e-13, 3.85675e-14, -1.28537e-15, 2.00524e-17, -1.27993e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-16.0377, -4.38412e-07, 5.61108e-06, -3.20826e-08, -3.90328e-08, 1.34667e-08, -2.44561e-09, 2.54149e-10, -1.47919e-11, 4.4187e-13, -5.11712e-15, 0.0, 0.0, 0.0, 0.0),
    29: (-0.443728, -8.66761e-07, -2.05558e-06, 2.62283e-07, -1.13787e-07, 2.3362e-08, -2.93241e-09, 2.42673e-10, -1.28418e-11, 3.52284e-13, 1.90141e-15, -5.08578e-16, 1.73953e-17, -2.8764e-19, 2.34539e-21),
}  # fmt: skip


def rows(d18, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-80975.653, 2.8, (1.7936, 37.1)),  # 1
        (43.117, 29.77, None),
        (-82.938, 2.2, (1.64, 60.1)),
        (214.176, 0.15, None),
        (153.896, 9.02, (1.92286, 18.9)),  # 5
        (-343.598, 1.13, None),
        (198.846, 14.41, (1.497, 81.5)),
        (-92.193, 8.92, None),
        (397.557, 8.89, (1.48749, 70.2)),
        (-141.693, 2.1, (1.84666, 23.8)),  # 10
        (-182.949, 0.2, None),
        (346.662, 2.1, (1.84666, 23.8)),
        (59.135, 17.03, (1.497, 81.5)),
        (-372.774, 1.55, None),
        (241.479, 9.49, (1.43875, 94.7)),  # 15
        (-194.701, 2.0, None),
        (136.007, 12.05, (1.76385, 48.5)),
        (-157.804, d18, None),
        (111.551, 1.25, (1.95375, 32.3)),
        (24.749, 7.06, None),  # 20
        (-37.681, 0.9, (1.552, 70.7)),
        (33.995, 7.47, (1.85478, 24.8)),
        (-64.164, 4.84, None),
        (-26.795, 0.9, (1.83481, 42.7)),
        (-55.693, d25, None),  # 25
        (-37.114, 0.9, (1.603, 65.4)),
        (121.589, 1.97, (1.85478, 24.8)),
        (-4752.316, d28, None),
        (56.75, 8.97, (1.90525, 35)),
        (-125.262, 0.2, None),  # 30
        (1018.417, 1.2, (1.95375, 32.3)),
        (74.495, 5.35, (1.618, 63.3)),
        (-921.244, 3.0, None),
        (0.0, d34, None),  # 34: stop
        (104.379, 1.8, (2.001, 29.1)),  # 35
        (42.34, 8.17, (1.497, 81.5)),
        (-70.551, 3.43, None),
        (127.421, 5.85, (1.51633, 64.1)),
        (-48.058, 1.1, (1.83481, 42.7)),
        (367.685, 37.96, None),  # 40
        (59.181, 8.13, (1.43875, 94.7)),
        (-46.735, 4.2, None),
        (203.248, 8.95, (1.8081, 22.8)),
        (-30.077, 1.1, (2.001, 29.1)),
        (28572.268, 0.88, None),  # 45
        (340.443, 7.42, (1.51742, 52.4)),
        (-24.606, 1.2, (1.8919, 37.1)),
        (58.804, 0.19, None),
        (36.642, 10.96, (1.48749, 70.2)),
        (-58.875, 39.46, None),  # 50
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
