"""US12313826B2/example-11: zoom lens, 17 elements, 4.429 to 523.001 mm, f/2.82 to 8.13. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d8, d17, d26, d29, d32, d36
    1: (4.429, 2.82, 42.718, 0.75, 80.493, 2.275, 14.58, 6.065, 0.5412),
    2: (14.376, 3.65, None, 41.177, 34.159, 10.638, 16.417, 4.795, 0.540842),
    3: (523.001, 8.128, None, 143.201, 1.024, 22.193, 33.124, 2.012, 0.542029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.21091e-05, -8.68271e-08, 0.0),
    21: (0.0, 3.10451e-05, -2.93413e-08, 7.5972e-10),
    30: (0.0, -1.73347e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d17, d26, d29, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (825.93933, 2.9, (1.804, 46.6)),  # 1
        (112.39133, 7.8, (1.437, 95.1)),
        (-453.66816, 0.1, None),
        (115.4917, 6.3, (1.49782, 82.57)),
        (9088.6642, 0.1, None),  # 5
        (0.0, 0.0, None),
        (133.81125, 4.7, (1.49782, 82.57)),
        (571.60343, d8, None),
        (55.85227, 1.3, (1.87071, 40.73)),
        (13.94864, 7.0, None),  # 10
        (-32.19593, 1.2, (1.8042, 46.5)),
        (57.84873, 0.1, None),
        (28.64191, 3.8, (1.902, 25.26)),
        (-70.26333, 1.6, None),
        (-20.59922, 1.0, (1.68348, 54.8)),  # 15
        (39.38825, 1.8, (1.92286, 20.88)),
        (139.67089, d17, None),
        (0.0, 0.6, None),  # 18: stop
        (0.0, 1.106, None),
        (13.03513, 4.1, (1.4971, 81.56)),  # 20
        (-80.65458, 2.8, None),
        (26.48603, 1.2, (1.91082, 35.25)),
        (11.88277, 2.0, None),
        (14.86421, 1.2, (1.7725, 49.62)),
        (11.8736, 3.6, (1.49782, 82.57)),  # 25
        (-35.53498, d26, None),
        (509.89664, 1.2, (1.53172, 48.78)),
        (-22.32829, 0.7, (1.497, 81.61)),
        (17.44965, d29, None),
        (18.42875, 2.0, (1.58913, 61.22)),  # 30
        (-31.60931, 0.6, (1.7552, 27.57)),
        (-241.53196, d32, None),
        (0.0, 0.4, (1.5168, 63.88)),
        (0.0, 0.7, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 35
        (0.0, d36, None),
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
