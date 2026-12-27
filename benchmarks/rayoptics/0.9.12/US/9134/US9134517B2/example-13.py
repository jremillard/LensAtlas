"""US9134517B2/example-13: zoom lens, 12 elements, 12.37 to 98.97 mm, f/3.66 to 5.88. RayOptics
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
    1: (12.37, 3.66, 46.28, 0.5, 27.9, 2.94, 6.77),
    2: (34.89, 5.36, None, 13.39, 9.41, 7.69, 17.04),
    3: (98.97, 5.88, None, 37.05, 0.5, 11.65, 17.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.79054e-06, -9.01129e-08, 0.0),
    11: (0.0, 1.12212e-05, -3.2038e-07, 0.0),
    12: (0.0, -4.60448e-06, -4.83434e-07, 0.0),
    13: (0.0, -6.22804e-05, -2.2273e-07, 0.0),
    14: (-0.96, 2.48978e-05, 3.24628e-07, -2.5167e-09),
    15: (0.0, 9.222e-05, -1.15938e-07, -3.13306e-09),
    22: (0.0, -3.48589e-05, 7.14848e-08, 0.0),
    23: (0.0, -3.97779e-05, 1.67389e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.0, 1.4, (1.84666, 23.78)),  # 1
        (40.408, 5.39, (1.497, 81.61)),
        (148.519, 0.15, None),
        (43.367, 3.64, (1.7725, 49.6)),
        (129.806, d5, None),  # 5
        (102.12, 0.7, (1.72916, 54.68)),
        (10.74, 6.87, None),
        (-53.754, 0.7, (1.52542, 55.78)),
        (30.828, 1.06, None),
        (62.171, 3.12, (1.63493, 23.9)),  # 10
        (-33.76, 1.24, None),
        (-20.508, 0.7, (1.52542, 55.78)),
        (-59.369, d13, None),
        (11.493, 3.48, (1.58313, 59.38)),
        (-36.204, 1.0, None),  # 15
        (0.0, 1.68, None),  # 16: stop
        (53.701, 0.7, (1.883, 40.8)),
        (8.323, 3.82, (1.497, 81.61)),
        (-17.545, d19, None),
        (-100.992, 0.7, (1.66998, 39.27)),  # 20
        (15.797, d21, None),
        (333.25, 4.0, (1.52542, 55.78)),
        (-25.969, 13.84, None),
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
