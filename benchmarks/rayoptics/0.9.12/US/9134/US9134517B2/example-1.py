"""US9134517B2/example-1: zoom lens, 12 elements, 12.62 to 100.96 mm, f/4 to 6.89. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21
    1: (12.62, 4.0, 45.75, 0.88, 23.99, 3.27, 6.21),
    2: (35.64, 5.87, None, 15.02, 9.08, 8.2, 14.8),
    3: (100.96, 6.89, None, 33.0, 0.5, 12.07, 16.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -7.12036e-07, -1.71159e-07, -1.97238e-09),
    9: (0.0, -2.79307e-05, -2.70047e-07, -1.73748e-09),
    14: (-1.266, 2.64892e-05, 3.12929e-08, 0.0),
    15: (0.0, 4.69689e-05, -1.2852e-07, 0.0),
    21: (-1.371, 5.1361e-05, -5.40004e-07, 5.51568e-10),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.0, 1.2, (1.80518, 25.42)),  # 1
        (41.946, 5.69, (1.497, 81.61)),
        (394.498, 0.29, None),
        (36.955, 4.08, (1.72916, 54.68)),
        (96.144, d5, None),  # 5
        (158.252, 1.0, (1.91082, 35.25)),
        (10.322, 5.49, None),
        (-36.151, 1.0, (1.88202, 37.22)),
        (111.381, 0.61, None),
        (39.405, 3.31, (1.94595, 17.98)),  # 10
        (-31.318, 0.95, None),
        (-22.0, 1.0, (2.001, 29.14)),
        (-59.444, d13, None),
        (13.134, 2.93, (1.58313, 59.38)),
        (-42.869, 2.0, None),  # 15
        (0.0, 2.0, None),  # 16: stop
        (24.943, 1.0, (1.90366, 31.32)),
        (8.272, 3.33, (1.497, 81.61)),
        (-24.256, d19, None),
        (-42.337, 1.0, (1.58313, 59.38)),  # 20
        (17.379, d21, None),
        (-156.382, 3.75, (1.61881, 63.85)),
        (-21.762, 13.76, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
