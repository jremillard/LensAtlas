"""US8928798B2/embodiment-1: zoom lens, 29 elements, 9 to 1080.01 mm, f/1.92 to 5.32. RayOptics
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
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d10, d17, d26, d29
    1: (9.0, 1.92, 31.43, 1.5, 280.94, 4.53, 3.54),
    2: (301.67, 1.92, 1.04, 176.62, 55.7, 54.24, 3.95),
    3: (1080.01, 5.32, 0.29, 190.82, 1.98, 58.59, 39.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0000000387001, 5.69989e-07, 1.81982e-10, -9.29556e-13, 2.42966e-15, -2.23609e-18),
    18: (0.0, 3.41822e-08, 3.56974e-11, -3.98779e-14, 1.66029e-17, -3.66398e-21),
    26: (0.0, 1.07577e-06, 2.28913e-10, -2.56816e-13, 2.63089e-16, -7.95027e-20),
}  # fmt: skip


def rows(d10, d17, d26, d29):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (6632.596, 6.0, (1.834, 37.2)),  # 1
        (334.796, 2.0, None),
        (343.28, 25.0, (1.43387, 95.1)),
        (-780.988, 25.0, None),
        (369.958, 26.5, (1.43387, 95.1)),  # 5
        (-705.086, 0.1, None),
        (221.685, 19.0, (1.43387, 95.1)),
        (668.299, 1.48, None),
        (198.633, 16.5, (1.497, 81.5)),
        (403.481, d10, None),  # 10
        (-491.871, 2.2, (2.0033, 28.3)),
        (47.8, 8.3, None),
        (-53.712, 1.45, (1.883, 40.8)),
        (115.319, 0.91, None),
        (115.945, 7.09, (1.95906, 17.5)),  # 15
        (-58.404, 2.2, (1.7725, 49.6)),
        (604.584, d17, None),
        (85.681, 15.35, (1.497, 81.5)),
        (-277.955, 0.5, None),
        (145.87, 11.4, (1.497, 81.5)),  # 20
        (-226.294, 0.1, None),
        (147.516, 11.53, (1.43875, 94.9)),
        (-171.258, 1.95, (1.84666, 23.8)),
        (378.364, 1.0, None),
        (127.931, 6.51, (1.497, 81.5)),  # 25
        (-484.294, d26, None),
        (0.0, 1.6, (1.883, 40.8)),
        (68.461, 4.7, (1.80809, 22.8)),
        (169.071, d29, None),
        (0.0, 5.0, None),  # 30: stop
        (-84.706, 1.7, (1.883, 40.8)),
        (68.204, 4.55, (1.80809, 22.8)),
        (-68.232, 2.0, None),
        (-38.899, 1.8, (1.883, 40.8)),
        (45.379, 4.5, (1.80809, 22.8)),  # 35
        (492.46, 7.0, None),
        (-287.22, 2.0, (1.72047, 34.7)),
        (28.523, 10.52, (1.51633, 64.1)),
        (-49.127, 0.2, None),
        (970.953, 16.24, (1.62041, 60.3)),  # 40
        (-188.388, 5.0, None),
        (94.144, 9.07, (1.53172, 48.8)),
        (-44.166, 1.0, None),
        (146.691, 2.0, (1.883, 40.8)),
        (27.695, 10.32, (1.51633, 64.1)),  # 45
        (-139.287, 1.0, None),
        (-195.214, 5.65, (1.48749, 70.2)),
        (-55.2, 2.0, (1.834, 37.2)),
        (-100.099, 1.2, None),
        (184.987, 4.0, (1.48749, 70.2)),  # 50
        (-249.083, 10.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 10.0, None),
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
