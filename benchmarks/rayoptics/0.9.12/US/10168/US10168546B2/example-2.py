"""US10168546B2/example-2: zoom lens, 28 elements, 9 to 1080.01 mm, f/1.85 to 5.6. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d10, d15, d18, d27
    1: (9.0, 1.85, 31.43, 2.78, 53.98, 230.13, 3.0),
    2: (300.0, 1.85, 1.05, 179.04, 5.87, 58.75, 46.24),
    3: (1080.01, 5.6, 0.29, 192.71, 5.0, 1.98, 90.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 4.75251e-07, 3.1009e-10, -9.85937e-13, 1.36448e-15, -6.91934e-19),
    18: (0.0, 4.04444e-07, 4.6261e-10, -1.17218e-12, 1.72458e-15, -1.12858e-18),
    20: (-13.4149, -5.55821e-07, 2.30199e-10, -7.33321e-14, 1.72749e-17, -2.05035e-21),
    26: (115.333, -2.25415e-07, -1.06849e-10, -7.7058e-14, 8.17951e-17, -4.81179e-20),
}  # fmt: skip


def rows(d10, d15, d18, d27):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7000.0, 6.0, (1.834, 37.2)),  # 1
        (356.376, 1.92, None),
        (354.498, 25.09, (1.43387, 95.1)),
        (-604.712, 26.01, None),
        (365.238, 19.93, (1.43387, 95.1)),  # 5
        (-1528.069, 0.25, None),
        (236.158, 19.6, (1.43387, 95.1)),
        (1240.318, 1.2, None),
        (208.601, 12.42, (1.497, 81.5)),
        (381.767, d10, None),  # 10
        (4604.939, 2.2, (2.0033, 28.3)),
        (56.758, 10.61, None),
        (-90.754, 1.4, (1.788, 47.4)),
        (60.346, 6.37, (1.95906, 17.5)),
        (2822.205, d15, None),  # 15
        (-77.611, 1.4, (1.834, 37.2)),
        (76.868, 4.27, (1.92286, 18.9)),
        (3094.419, d18, None),
        (288.163, 12.15, (1.60311, 60.6)),
        (-129.586, 0.5, None),  # 20
        (88.724, 15.26, (1.497, 81.5)),
        (-483.672, 0.2, None),
        (111.193, 2.5, (1.84666, 23.8)),
        (57.537, 19.13, (1.43875, 94.9)),
        (-443.098, 0.16, None),  # 25
        (446.0, 3.99, (1.497, 81.5)),
        (-1480.372, d27, None),
        (0.0, 1.64, None),  # 28: stop
        (-961.357, 1.4, (1.883, 40.8)),
        (54.169, 4.35, (1.80518, 25.4)),  # 30
        (-32540.64, 4.59, None),
        (-68.81, 1.85, (1.816, 46.6)),
        (83.462, 0.32, None),
        (37.894, 4.29, (1.80809, 22.8)),
        (143.041, 3.78, None),  # 35
        (-150.325, 1.58, (1.883, 40.8)),
        (78.201, 10.0, None),
        (-90.545, 1.91, (1.71736, 29.5)),
        (97.481, 14.91, (1.6516, 58.5)),
        (-74.406, 3.2, None),  # 40
        (-403.126, 6.68, (1.54814, 45.8)),
        (-56.456, 3.12, None),
        (-257.236, 3.07, (1.883, 40.8)),
        (40.035, 9.25, (1.51742, 52.4)),
        (-64.123, 0.2, None),  # 45
        (1267.155, 8.18, (1.497, 81.5)),
        (-30.062, 2.5, (1.83481, 42.7)),
        (-88.524, 1.18, None),
        (120.705, 5.78, (1.54814, 45.8)),
        (-51.632, 14.45, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 15.05, None),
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
