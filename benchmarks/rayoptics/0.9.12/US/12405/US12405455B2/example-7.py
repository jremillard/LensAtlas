"""US12405455B2/example-7: zoom lens, 27 elements, 4.5 to 59.99 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33, d35
    1: (4.5, 1.9, 50.71, 0.65, 42.42, 15.45, 7.42),
    2: (16.51, 1.9, 18.43, 37.62, 5.41, 18.86, 4.05),
    3: (59.99, 2.8, 5.24, 53.47, 4.56, 2.11, 5.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 6.81313e-06, 4.79471e-06, -1.9184e-07, 1.09101e-08, -3.0474e-10, 7.85275e-12, -1.17561e-12, 9.4925e-14, -4.11498e-15, 1.11174e-16, -1.90019e-18, 1.85317e-20, -7.32675e-23, -6.47635e-26),
    3: (0.0, -5.37483e-06, -2.88353e-06, 4.33123e-07, -7.32735e-08, 9.09152e-09, -7.11623e-10, 3.03607e-11, -3.23231e-13, -3.27297e-14, 1.59758e-15, -1.78387e-17, -6.51939e-19, 2.23171e-20, -2.03836e-22),
    10: (0.0, -1.6056e-06, 1.24811e-06, -1.67398e-08, 1.37302e-08, -2.65872e-09, 2.7193e-10, -1.44572e-11, 2.08643e-13, 1.68256e-14, -7.68e-16, -4.85868e-18, 1.05314e-18, -2.6414e-20, 2.19108e-22),
    34: (-8.55475, 0.0, 1.00844e-06, 0.0, -2.95364e-09, 0.0, 1.16661e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1192.402, 2.5, (1.83481, 42.7)),  # 1
        (30.426, 16.96, None),
        (137.578, 2.0, (1.83481, 42.7)),
        (78.229, 10.11, None),
        (-100.411, 1.8, (1.83481, 42.7)),  # 5
        (-481.398, 0.15, None),
        (93.872, 3.85, (1.92286, 18.9)),
        (257.624, 2.21, None),
        (179.156, 7.63, (1.603, 65.4)),
        (-106.058, 4.41, None),  # 10
        (4935.437, 8.72, (1.43387, 95.1)),
        (-55.764, 0.65, None),
        (-57.428, 1.7, (1.8, 29.8)),
        (-104.843, 0.18, None),
        (173.505, 1.7, (1.9165, 31.6)),  # 15
        (56.124, 12.67, (1.43875, 94.7)),
        (-148.337, 0.4, None),
        (4271.888, 9.14, (1.43387, 95.1)),
        (-62.811, 0.4, None),
        (143.432, 7.53, (1.76385, 48.5)),  # 20
        (-146.52, d21, None),
        (106.192, 0.7, (2.001, 29.1)),
        (18.267, 4.25, None),
        (-54.292, 0.7, (1.43875, 94.7)),
        (89.426, 2.07, None),  # 25
        (-193.06, 5.57, (1.85478, 24.8)),
        (-15.511, 0.7, (1.883, 40.8)),
        (140.345, 0.21, None),
        (39.231, 2.87, (1.64769, 33.8)),
        (-209.632, d30, None),  # 30
        (-34.647, 0.8, (1.72916, 54.7)),
        (49.836, 2.41, (1.84666, 23.8)),
        (4117.439, d33, None),
        (59.371, 6.11, (1.58913, 61.1)),
        (-59.288, d35, None),  # 35
        (0.0, 2.45, None),  # 36: stop
        (196.135, 4.72, (1.51742, 52.4)),
        (-47.588, 1.0, (1.83481, 42.7)),
        (-156.75, 35.5, None),
        (62.539, 5.6, (1.6398, 34.5)),  # 40
        (-48.447, 1.79, None),
        (-70.201, 0.9, (1.883, 40.8)),
        (29.203, 5.31, (1.48749, 70.2)),
        (-106.84, 0.2, None),
        (64.763, 7.66, (1.43875, 94.7)),  # 45
        (-21.285, 0.9, (2.001, 29.1)),
        (-59.87, 0.13, None),
        (175.318, 4.8, (1.618, 63.3)),
        (-35.144, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.45, None),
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
