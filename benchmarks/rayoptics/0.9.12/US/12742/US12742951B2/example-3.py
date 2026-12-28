"""US12742951B2/example-3: zoom lens, 29 elements, 16.57 to 141.12 mm, f/3.11 to 4.11. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33, d34
    1: (16.57, 3.11, 41.77, 1.15, 51.22, 6.5, 3.15, 2.0),
    2: (49.64, 2.79, 16.6, 38.63, 8.64, 14.64, 0.5, 1.6),
    3: (141.12, 4.11, 5.99, 57.15, 4.38, 0.8, 0.5, 1.19),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1032.86, -9.63982e-07, 1.01446e-06, -3.11557e-08, 1.99948e-09, -1.23164e-10, 6.47002e-12, -2.66847e-13, 8.26746e-15, -1.53173e-16, -1.30938e-19, 8.298e-20, -1.86815e-21, 1.71301e-23, -5.37265e-26),
    8: (-0.500024, -4.72093e-08, 5.88521e-07, -3.87237e-09, 4.04912e-10, -1.92315e-11, 2.33313e-13, 1.77457e-14, -8.70831e-16, 1.54121e-17, -1.05191e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-0.357906, -1.97411e-06, 5.54135e-06, -1.0005e-07, -5.36395e-08, 1.72704e-08, -2.66631e-09, 2.48154e-10, -1.33626e-11, 3.61534e-13, -3.27118e-15, 0.0, 0.0, 0.0, 0.0),
    29: (1.71424, 1.32513e-08, -2.82397e-06, 2.55488e-07, -1.00565e-07, 2.14769e-08, -2.83914e-09, 2.42368e-10, -1.28763e-11, 3.47724e-13, 1.8213e-15, -4.90439e-16, 1.78348e-17, -3.46418e-19, 3.44697e-21),
}  # fmt: skip


def rows(d18, d25, d28, d33, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (682.597, 2.8, (1.801, 35)),  # 1
        (44.019, 28.11, None),
        (-75.579, 2.2, (1.63854, 55.4)),
        (271.041, 0.15, None),
        (164.204, 7.32, (1.95906, 17.5)),  # 5
        (-419.663, 1.13, None),
        (196.967, 13.71, (1.53775, 74.7)),
        (-91.986, 5.98, None),
        (390.132, 10.37, (1.48749, 70.2)),
        (-87.834, 2.1, (1.84666, 23.8)),  # 10
        (-166.917, 0.2, None),
        (130.921, 2.1, (1.80518, 25.4)),
        (56.379, 11.13, (1.43875, 94.7)),
        (287.62, 0.41, None),
        (166.994, 7.34, (1.43387, 95.1)),  # 15
        (-242.971, 0.2, None),
        (217.677, 8.47, (1.76385, 48.5)),
        (-136.489, d18, None),
        (67.023, 1.25, (1.95375, 32.3)),
        (23.164, 7.54, None),  # 20
        (-31.887, 0.9, (1.53775, 74.7)),
        (35.834, 7.61, (1.85478, 24.8)),
        (-59.879, 3.46, None),
        (-25.848, 0.9, (1.8515, 40.8)),
        (-63.017, d25, None),  # 25
        (-41.947, 0.9, (1.603, 65.4)),
        (201.255, 1.75, (1.85478, 24.8)),
        (-723.779, d28, None),
        (74.615, 5.31, (1.90525, 35)),
        (-130.844, 0.2, None),  # 30
        (-938.922, 1.2, (1.95375, 32.3)),
        (124.736, 4.9, (1.618, 63.3)),
        (-94.103, d33, None),
        (0.0, d34, None),  # 34: stop
        (184.408, 1.57, (2.001, 29.1)),  # 35
        (54.629, 7.64, (1.497, 81.5)),
        (-70.903, 0.38, None),
        (139.687, 6.12, (1.51633, 64.1)),
        (-54.704, 1.81, (1.83481, 42.7)),
        (842.741, 49.2, None),  # 40
        (65.355, 9.09, (1.43875, 94.7)),
        (-50.154, 3.87, None),
        (121.895, 9.17, (1.8081, 22.8)),
        (-32.947, 1.1, (2.001, 29.1)),
        (141.812, 1.0, None),  # 45
        (113.862, 10.3, (1.51742, 52.4)),
        (-25.202, 1.2, (1.8919, 37.1)),
        (53.312, 0.93, None),
        (38.396, 11.6, (1.48749, 70.2)),
        (-50.176, 39.33, None),  # 50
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
