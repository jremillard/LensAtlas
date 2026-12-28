"""US12800886B2/example-1: zoom lens, 27 elements, 4.26 to 65.29 mm, f/1.87 to 3.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33, d39
    1: (4.26, 1.87, 52.21, 0.47, 27.65, 16.8, 61.12),
    2: (15.5, 1.86, 19.54, 34.24, 4.81, 19.5, 47.49),
    3: (65.29, 3.06, 4.81, 47.41, 3.25, 2.1, 53.27),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 4.11397e-05, 2.84749e-06, 3.88082e-07, -4.7298e-08, 2.10099e-09, -3.14612e-11, -1.07103e-12, 9.09207e-14, -3.93486e-15, 1.11026e-16, -1.84824e-18, 1.64083e-20, -8.23382e-23, 3.93184e-25),
    3: (0.0, -2.71914e-05, -5.14521e-07, 2.02826e-07, -6.20253e-08, 9.51601e-09, -7.56683e-10, 3.14741e-11, -3.25392e-13, -3.27113e-14, 1.57466e-15, -1.73567e-17, -6.47873e-19, 2.23429e-20, -2.07821e-22),
    10: (0.0, -1.01147e-05, 2.75132e-06, -7.53981e-08, 2.08109e-08, -3.16716e-09, 2.91496e-10, -1.46328e-11, 2.00838e-13, 1.68471e-14, -7.68144e-16, -5.56537e-18, 1.11564e-18, -2.76125e-20, 2.19134e-22),
    35: (7.99321, 0.0, -3.7215e-06, 0.0, 1.86956e-09, 0.0, -4.16672e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d39):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-945.881, 2.5, (1.83481, 42.7)),  # 1
        (29.27, 18.31, None),
        (280.173, 2.0, (1.83481, 42.7)),
        (155.87, 5.45, None),
        (-375.961, 1.8, (1.83481, 42.7)),  # 5
        (225.928, 0.15, None),
        (84.818, 3.18, (1.92286, 18.9)),
        (163.735, 1.67, None),
        (105.795, 7.28, (1.603, 65.4)),
        (-150.548, 4.41, None),  # 10
        (-4717.965, 4.81, (1.43387, 95.1)),
        (-94.98, 0.3, None),
        (-88.919, 1.7, (1.8, 29.8)),
        (-232.086, 0.18, None),
        (175.795, 1.7, (1.9165, 31.6)),  # 15
        (49.947, 16.88, (1.43875, 94.7)),
        (-59.093, 0.4, None),
        (96.943, 9.06, (1.43387, 95.1)),
        (-139.95, 0.4, None),
        (226.739, 8.09, (1.76385, 48.5)),  # 20
        (-96.159, d21, None),
        (116.531, 0.7, (2.001, 29.1)),
        (15.705, 2.44, None),
        (-221.676, 0.7, (1.43875, 94.7)),
        (29.388, 2.33, None),  # 25
        (-297.693, 5.26, (1.85478, 24.8)),
        (-11.681, 0.7, (1.883, 40.8)),
        (79.733, 0.21, None),
        (28.756, 2.74, (1.64769, 33.8)),
        (3447.924, d30, None),  # 30
        (-33.37, 0.8, (1.72916, 54.7)),
        (67.737, 2.57, (1.84666, 23.8)),
        (-860.675, d33, None),
        (0.0, 1.2, None),  # 34: stop
        (93.76, 4.97, (1.59522, 67.7)),  # 35
        (-80.813, 0.2, None),
        (405.249, 5.77, (1.53172, 48.8)),
        (-31.138, 1.0, (1.883, 40.8)),
        (-50.564, d39, None),
        (67.65, 4.97, (1.6398, 34.5)),  # 40
        (-56.802, 2.51, None),
        (-125.211, 0.9, (1.883, 40.8)),
        (27.932, 4.22, (1.48749, 70.2)),
        (363.12, 0.2, None),
        (59.287, 8.08, (1.43875, 94.7)),  # 45
        (-20.425, 0.9, (2.001, 29.1)),
        (-45.91, 0.13, None),
        (72.344, 5.7, (1.48749, 70.2)),
        (-35.435, 3.31, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.3, None),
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
