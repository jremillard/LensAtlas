"""US8755126B2/embodiment-6: zoom lens, 24 elements, 9.3 to 651 mm, f/1.85 to 3.45. RayOptics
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
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d10, d15, d17, d26
    1: (9.3, 1.85, 30.6, 2.96, 91.94, 174.48, 3.0),
    2: (80.0, 1.85, 3.93, 139.03, 23.15, 82.58, 27.63),
    3: (651.0, 3.45, 0.48, 191.62, 29.46, 2.21, 49.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 4.37115e-07, 1.06216e-10, -8.78096e-13, 1.67797e-15, -1.10768e-18),
    19: (-12.998, -4.39306e-07, 1.81695e-10, -8.89472e-14, 4.73968e-17, -1.13684e-20),
    25: (17.3345, -2.24032e-08, -1.62677e-10, -3.43521e-14, 9.97369e-17, -4.51601e-20),
}  # fmt: skip


def rows(d10, d15, d17, d26):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7000.0, 6.0, (1.834, 37.2)),  # 1
        (364.04, 1.51, None),
        (350.866, 25.54, (1.43387, 95.1)),
        (-519.819, 25.35, None),
        (490.733, 17.92, (1.43387, 95.1)),  # 5
        (-855.009, 0.25, None),
        (205.35, 16.97, (1.43387, 95.1)),
        (543.579, 1.2, None),
        (197.656, 12.82, (1.497, 81.5)),
        (373.593, d10, None),  # 10
        (-1586.096, 2.2, (2.0033, 28.3)),
        (47.555, 10.91, None),
        (-68.039, 1.4, (1.883, 40.8)),
        (57.622, 7.73, (1.95906, 17.5)),
        (-163.533, d15, None),  # 15
        (-85.736, 1.7, (1.43875, 94.9)),
        (-3294.065, d17, None),
        (395.258, 10.66, (1.60311, 60.6)),
        (-132.287, 0.5, None),
        (85.476, 12.68, (1.59201, 67)),  # 20
        (-464.841, 0.2, None),
        (116.971, 2.5, (1.84666, 23.8)),
        (53.812, 15.49, (1.43875, 94.9)),
        (6560.382, 0.95, None),
        (308.808, 4.92, (1.60311, 60.6)),  # 25
        (-1604.987, d26, None),
        (0.0, 0.85, None),  # 27: stop
        (235.25, 1.4, (1.883, 40.8)),
        (80.496, 3.57, (1.92286, 18.9)),
        (836.152, 5.34, None),  # 30
        (-84.028, 1.85, (1.816, 46.6)),
        (73.063, 0.19, None),
        (26.566, 2.68, (1.80809, 22.8)),
        (31.528, 5.9, None),
        (-115.361, 1.58, (1.883, 40.8)),  # 35
        (153.852, 31.99, None),
        (-258.335, 3.07, (1.834, 37.2)),
        (29.722, 8.36, (1.51742, 52.4)),
        (-38.281, 0.2, None),
        (157.674, 6.69, (1.43875, 94.9)),  # 40
        (-27.27, 2.5, (1.883, 40.8)),
        (-67.37, 1.18, None),
        (112.278, 6.9, (1.54814, 45.8)),
        (-37.696, 14.45, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 45
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 11.38, None),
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
