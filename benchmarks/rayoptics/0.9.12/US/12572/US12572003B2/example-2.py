"""US12572003B2/example-2: zoom lens, 28 elements, 14 to 560 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d14, d24, d29, d31
    1: (14.0, 2.8, 21.45, 1.68, 90.41, 26.15, 15.22),
    2: (88.54, 2.8, 3.55, 87.59, 11.68, 31.09, 3.1),
    3: (560.0, 5.1, 0.56, 114.17, 8.79, 1.94, 8.55),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    24: (0.0, 2.82395e-06, -1.39031e-05, -7.46597e-09, 1.23886e-09, -9.43023e-10, 9.99239e-11, 0.0, -2.79043e-13, 0.0, 5.2665e-16),
    30: (-5.07198, 0.0, 9.50981e-07, 0.0, -1.46718e-09, 0.0, 4.78513e-13, 0.0, 3.76242e-15, 0.0, -6.56234e-18),
}  # fmt: skip


def rows(d14, d24, d29, d31):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (205.86, 3.0, (1.755, 52.3)),  # 1
        (141.11, 3.38, None),
        (162.2, 13.67, (1.43387, 95.1)),
        (-696.139, 0.47, None),
        (-8368.031, 3.0, (1.755, 52.3)),  # 5
        (149.934, 1.25, None),
        (143.299, 12.75, (1.43387, 95.1)),
        (-24298.691, 13.35, None),
        (179.863, 8.89, (1.43387, 95.1)),
        (1161.166, 0.2, None),  # 10
        (164.642, 11.77, (1.43387, 95.1)),
        (-1365.806, 0.48, None),
        (114.265, 6.27, (1.43387, 95.1)),
        (181.786, d14, None),
        (176.724, 1.4, (1.6993, 51.1)),  # 15
        (35.603, 1.89, None),
        (44.882, 12.04, (1.6131, 44.4)),
        (-38.744, 1.3, (1.59522, 67.7)),
        (23.172, 5.01, None),
        (53.667, 1.3, (1.63858, 55.2)),  # 20
        (30.893, 6.45, (1.673, 38.3)),
        (-112.312, 2.91, None),
        (-33.25, 1.2, (1.59522, 67.7)),
        (89.826, d24, None),
        (-244.613, 1.0, (1.6993, 51.1)),  # 25
        (26.463, 3.02, (1.74951, 35.3)),
        (148.787, 2.45, None),
        (-41.792, 1.0, (1.59522, 67.7)),
        (442.162, d29, None),
        (52.312, 6.45, (1.59522, 67.7)),  # 30
        (-83.486, d31, None),
        (0.0, 0.3, None),  # 32: stop
        (65.297, 3.55, (1.43875, 94.9)),
        (-248.716, 0.2, None),
        (176.843, 5.81, (1.43875, 94.9)),  # 35
        (-43.462, 1.3, (1.64, 60.1)),
        (-134.169, 0.2, None),
        (72.5, 1.3, (1.64, 60.1)),
        (29.388, 33.97, None),
        (21.422, 7.08, (1.43875, 94.9)),  # 40
        (-52.222, 0.2, None),
        (45.862, 6.15, (1.43875, 94.9)),
        (-22.593, 1.2, (1.6516, 58.5)),
        (15.929, 2.15, None),
        (22.421, 4.13, (1.51633, 64.1)),  # 45
        (-34.989, 1.2, (2.001, 29.1)),
        (42.073, 7.53, None),
        (47.198, 4.7, (1.78472, 25.7)),
        (-74.967, 1.2, (1.8592, 33)),
        (-60.279, 4.87, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.4, None),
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
