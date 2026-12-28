"""US9207439B2/embodiment-4: zoom lens, 26 elements, 18.5 to 125.38 mm, f/2.77 to 3.66. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d17, d21, d24, d27
    1: (18.5, 2.77, 39.04, 0.33, 13.8, 38.44, 22.04),
    2: (64.72, 2.77, 13.05, 44.38, 11.01, 3.83, 15.39),
    3: (125.38, 3.66, 6.82, 55.4, 2.14, 15.07, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (18.9043, 9.74647e-08, 1.90772e-10, -2.98807e-13, 1.09246e-16, 1.27731e-20, -2.09283e-23, 3.63735e-27),
    7: (-24.0898, -2.11485e-07, -6.31059e-11, 1.22005e-13, -4.67965e-17, -2.52977e-21, 1.24714e-23, -2.17199e-27),
}  # fmt: skip


def rows(d17, d21, d24, d27):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (226.101, 2.7, (1.7725, 49.6)),  # 1
        (44.306, 26.14, None),
        (-130.79, 2.2, (1.7725, 49.6)),
        (207.823, 0.2, None),
        (116.035, 6.99, (1.95906, 17.5)),  # 5
        (714.649, 0.5, None),
        (202.656, 12.6, (1.60311, 60.6)),
        (-91.158, 11.93, None),
        (-68.521, 2.0, (1.84666, 23.8)),
        (-86.983, 7.68, None),  # 10
        (321.18, 1.4, (1.84666, 23.8)),
        (65.869, 12.81, (1.497, 81.5)),
        (-384.669, 0.2, None),
        (280.395, 7.1, (1.59522, 67.7)),
        (-215.303, 0.2, None),  # 15
        (153.621, 8.83, (1.7725, 49.6)),
        (-140.533, d17, None),
        (46.349, 1.2, (2.001, 29.1)),
        (27.608, 6.54, None),
        (-87.445, 1.2, (1.883, 40.8)),  # 20
        (54.87, d21, None),
        (80.707, 4.13, (1.72047, 34.7)),
        (-62.385, 1.0, (1.497, 81.5)),
        (471.774, d24, None),
        (-37.865, 1.0, (1.7725, 49.6)),  # 25
        (52.253, 4.0, (1.92286, 18.9)),
        (-176.862, d27, None),
        (0.0, 1.5, None),  # 28: stop
        (755.277, 3.02, (1.7725, 49.6)),
        (-126.031, 0.15, None),  # 30
        (94.216, 3.15, (1.7725, 49.6)),
        (1040.417, 0.15, None),
        (37.128, 9.53, (1.48749, 70.2)),
        (-52.728, 1.0, (1.883, 40.8)),
        (2712.724, 9.72, None),  # 35
        (81.344, 4.6, (1.60311, 60.6)),
        (-73.512, 0.1, None),
        (28.412, 5.05, (1.48749, 70.2)),
        (-200.725, 1.0, (1.80518, 25.4)),
        (21.818, 4.76, None),  # 40
        (30.189, 5.65, (1.48749, 70.2)),
        (-27.517, 1.0, (2.00069, 25.5)),
        (49.039, 10.94, None),
        (100.883, 5.44, (1.92286, 18.9)),
        (-41.914, 1.0, (2.00069, 25.5)),  # 45
        (-69.795, 50.08, None),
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
