"""US11221463B2/example-13: zoom lens, 14 elements, 8.14 to 24.79 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.14, 4.08, 55.77, 25.37, 25.81, 1.0),
    2: (14.21, 4.08, None, 7.91, 14.08, 14.95),
    3: (24.79, 4.08, None, 0.3, 5.6, 37.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.16407e-05, -1.33564e-07, -1.67225e-10, 3.17284e-13),
    4: (-0.788, 7.15666e-05, 5.64282e-08, -3.46771e-09, 8.19242e-12),
    8: (0.0, -5.61126e-06, -2.72213e-07, 6.46605e-10, 0.0),
    9: (0.0, -4.01083e-06, -2.79305e-07, 8.0785e-10, 0.0),
    11: (0.0, -1.14534e-05, -2.35138e-08, -1.98849e-11, 0.0),
    12: (0.0, 1.91802e-05, -5.17539e-08, -6.42213e-10, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.989, 2.4, (1.7725, 49.6)),  # 1
        (18.795, 2.2, None),
        (19.677, 2.5, (1.7432, 49.34)),
        (10.381, 16.2, None),
        (-30.883, 1.8, (1.437, 95.1)),  # 5
        (40.724, 5.33, (1.90043, 37.37)),
        (13917.619, d7, None),
        (48.676, 3.68, (1.55332, 71.68)),
        (4059.22, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (15.485, 6.28, (1.55332, 71.68)),
        (-85.231, 1.73, None),
        (22.227, 1.73, (1.437, 95.1)),
        (81.222, 1.0, (1.816, 46.62)),
        (14.604, 1.0, None),  # 15
        (44.621, 4.34, (1.497, 81.61)),
        (-9.129, 0.9, (1.816, 46.62)),
        (25.766, 3.95, (1.54072, 47.23)),
        (-12.983, d19, None),
        (-321.762, 0.8, (1.74339, 40.17)),  # 20
        (94.155, 0.3, None),
        (24.287, 5.0, (1.53775, 74.7)),
        (-60.967, 1.0, None),
        (-78.174, 1.0, (2.00357, 29.02)),
        (-684.923, 16.21, None),  # 25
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
