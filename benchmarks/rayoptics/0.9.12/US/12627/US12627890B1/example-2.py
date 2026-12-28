"""US12627890B1/example-2: zoom lens, 20 elements, 28.85 to 67.89 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d29, d31, d33, d38
    1: (28.85, 2.91, 36.87, 0.8, 12.97, 7.2, 4.66, 7.97, 6.61, 0.030436),
    2: (42.52, 2.91, 26.985, 12.41, 6.73, 4.35, 3.7, 8.97, 14.57, 0.008272),
    3: (67.89, 2.91, 17.68, 26.4, 1.54, 2.46, 2.0, 12.72, 24.44, -0.058127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -3.72279e-06, 1.51407e-07, -6.25877e-10, 1.7217e-12, -2.05822e-15, 1.82844e-19),
    9: (0.0, 1.08184e-06, 1.45698e-07, -3.41407e-10, 5.40626e-13, 0.0, 0.0),
    16: (0.0, -3.03439e-06, -8.07472e-09, 1.76716e-11, -1.36596e-13, 0.0, 0.0),
    28: (0.0, -1.34567e-05, -1.47211e-10, 3.2665e-12, 0.0, 0.0, 0.0),
    29: (0.0, 8.46551e-06, -2.50563e-08, 4.86577e-11, -1.29323e-13, 0.0, 0.0),
    30: (0.0, 1.1874e-05, -2.16131e-08, -1.14496e-11, 0.0, 0.0, 0.0),
    31: (0.0, 1.17853e-05, 1.85197e-10, -9.28571e-11, -3.55597e-16, 0.0, 0.0),
    32: (0.0, 2.15903e-06, -1.0583e-10, 4.31139e-12, -1.5659e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d29, d31, d33, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.51, 1.8, (1.89286, 20.4)),  # 1
        (88.364, 4.74, (1.59282, 68.6)),
        (284.581, 0.25, None),
        (66.534, 5.16, (1.8042, 46.5)),
        (195.009, d5, None),  # 5
        (40.864, 1.2, (1.8042, 46.5)),
        (17.85, 6.41, None),
        (8515.126, 1.0, (1.76802, 49.2)),
        (58.593, 2.21, None),
        (-155.302, 0.8, (1.61772, 49.8)),  # 10
        (19.504, 4.06, (1.963, 24.1)),
        (81.646, 4.69, None),
        (-22.251, 0.8, (1.6968, 55.5)),
        (-34.027, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (41.92, 3.51, (1.85108, 40.1)),
        (-577.034, 0.2, None),
        (82.902, 3.61, (1.437, 95.1)),
        (-61.858, 0.9, (1.713, 53.9)),
        (291.272, d20, None),  # 20
        (0.0, -1.1, None),
        (29.179, 0.9, (2.001, 29.1)),
        (17.815, 5.71, (1.497, 81.6)),
        (153.921, 0.2, None),
        (98.115, 5.49, (1.437, 95.1)),  # 25
        (-24.7, 0.9, (1.8061, 33.3)),
        (76.247, 0.2, None),
        (39.575, 7.12, (1.85135, 40.1)),
        (-27.153, d29, None),
        (97.816, 0.9, (1.85135, 40.1)),  # 30
        (28.182, d31, None),
        (39.196, 3.7, (1.61875, 63.7)),
        (92.01, d33, None),
        (-62.179, 4.02, (1.92286, 18.9)),
        (-34.405, 3.12, None),  # 35
        (-29.005, 1.2, (1.755, 52.3)),
        (-167.638, 15.3, None),
        (0.0, d38, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
