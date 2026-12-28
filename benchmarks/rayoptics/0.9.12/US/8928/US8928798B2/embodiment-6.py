"""US8928798B2/embodiment-6: zoom lens, 27 elements, 8.6 to 860 mm, f/1.95 to 4.4. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d28
    1: (8.6, 1.95, 32.6, 1.8, 286.34, 4.05, 5.42),
    2: (329.41, 1.95, 0.96, 179.99, 57.49, 23.25, 36.88),
    3: (860.0, 4.4, 0.37, 187.8, 10.59, 34.99, 64.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-0.00000000239205, 1.04812e-06, 4.56753e-10, -2.01813e-12, 4.03875e-15, -2.90787e-18),
    18: (0.0, -2.28878e-07, 2.45145e-10, -5.53365e-14, -3.29084e-17, 1.64246e-20),
    25: (0.0, 1.59503e-06, 5.92e-10, -4.8863e-13, 2.13357e-16, 3.1691e-21),
}  # fmt: skip


def rows(d10, d17, d25, d28):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (14339.614, 6.0, (1.834, 37.2)),  # 1
        (352.279, 2.0, None),
        (371.866, 23.0, (1.43387, 95.1)),
        (-722.314, 24.39, None),
        (345.112, 22.7, (1.43387, 95.1)),  # 5
        (-1283.072, 0.1, None),
        (255.74, 19.6, (1.43387, 95.1)),
        (1957.305, 1.65, None),
        (194.644, 14.9, (1.497, 81.5)),
        (402.006, d10, None),  # 10
        (-492.188, 2.2, (2.0033, 28.3)),
        (61.508, 10.55, None),
        (-56.711, 1.45, (1.816, 46.6)),
        (96.272, 1.22, None),
        (149.061, 6.42, (1.95906, 17.5)),  # 15
        (-70.403, 1.84, (1.6968, 55.5)),
        (193.123, d17, None),
        (80.853, 14.55, (1.43875, 94.9)),
        (-306.449, 0.5, None),
        (64.055, 16.08, (1.497, 81.5)),  # 20
        (-806.468, 0.65, None),
        (228.707, 2.0, (1.84666, 23.8)),
        (76.84, 1.88, None),
        (73.646, 10.87, (1.497, 81.5)),
        (-180.095, d25, None),  # 25
        (389.976, 1.65, (1.7725, 49.6)),
        (70.589, 3.72, (1.80809, 22.8)),
        (107.24, d28, None),
        (0.0, 5.0, None),  # 29: stop
        (-98.456, 1.4, (1.883, 40.8)),  # 30
        (67.24, 4.67, (1.80809, 22.8)),
        (-110.668, 2.0, None),
        (-95.143, 1.4, (1.883, 40.8)),
        (172.908, 8.95, None),
        (2745.243, 1.5, (1.72916, 54.7)),  # 35
        (26.793, 3.77, (1.80518, 25.4)),
        (56.558, 4.21, None),
        (-36.578, 8.8, (1.65844, 50.9)),
        (-57.099, 7.0, None),
        (80.622, 5.83, (1.51823, 58.9)),  # 40
        (-61.345, 0.22, None),
        (90.465, 1.5, (1.834, 37.2)),
        (27.509, 6.03, (1.51633, 64.1)),
        (-4129.142, 1.71, None),
        (-244.738, 6.69, (1.51633, 64.1)),  # 45
        (-28.872, 1.5, (1.85026, 32.3)),
        (-59.503, 0.2, None),
        (61.47, 5.34, (1.51633, 64.1)),
        (-59.836, 8.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 10.16, None),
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
