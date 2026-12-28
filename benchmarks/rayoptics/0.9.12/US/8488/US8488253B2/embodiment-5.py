"""US8488253B2/embodiment-5: zoom lens, 27 elements, 30 to 240.01 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d33, d52
    1: (30.0, 2.8, 27.4, 0.7, 94.1, 11.12, 1.8, 45.543139),
    2: (61.17, 2.8, 14.26, 41.31, 37.62, 23.76, 5.02, 45.547383),
    3: (89.34, 2.8, 9.87, 56.7, 15.33, 28.03, 7.65, 45.539009),
    4: (121.04, 2.8, 7.32, 67.36, 4.6, 27.43, 8.32, 45.530702),
    5: (240.01, 2.8, 3.71, 86.02, 16.13, 3.76, 1.79, 45.485265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.83956, -1.109e-09, 1.13486e-12, 4.72225e-16, -1.63366e-19, 1.77698e-23),
    19: (79.0027, 1.53253e-07, -1.38868e-09, 1.52527e-12, -2.14292e-15, -1.78341e-18),
}  # fmt: skip


def rows(d18, d26, d29, d33, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6789.5, 10.5, (1.60311, 60.6)),  # 1
        (-316.819, 13.29, None),
        (-273.538, 3.3, (1.6968, 55.5)),
        (148.689, 1.08, None),
        (130.544, 8.05, (1.80809, 22.8)),  # 5
        (237.359, 15.9, None),
        (-175.038, 3.2, (1.7725, 49.6)),
        (940.865, 1.1, None),
        (219.161, 19.57, (1.60311, 60.6)),
        (-164.924, 0.2, None),  # 10
        (209.351, 3.1, (1.84666, 23.8)),
        (112.342, 2.14, None),
        (133.373, 15.29, (1.43387, 95.1)),
        (-421.039, 2.5, None),
        (161.872, 10.1, (1.43387, 95.1)),  # 15
        (-1920.492, 0.2, None),
        (101.42, 11.24, (1.497, 81.5)),
        (513.546, d18, None),
        (225.182, 1.5, (1.7725, 49.6)),
        (29.043, 10.32, None),  # 20
        (-44.737, 1.2, (1.618, 63.3)),
        (164.036, 0.15, None),
        (65.711, 10.74, (1.72047, 34.7)),
        (-44.484, 0.96, None),
        (-36.749, 1.2, (1.618, 63.3)),  # 25
        (-183.639, d26, None),
        (-89.025, 1.5, (1.755, 52.3)),
        (369.683, 3.5, (1.92286, 18.9)),
        (-603.636, d29, None),
        (-604.961, 4.86, (1.618, 63.3)),  # 30
        (-70.764, 0.2, None),
        (185.252, 3.69, (1.60311, 60.6)),
        (-508.303, d33, None),
        (0.0, 2.0, None),  # 34: stop
        (56.31, 8.59, (1.48749, 70.2)),  # 35
        (-83.084, 1.5, (2.00069, 25.5)),
        (131.7, 0.2, None),
        (42.831, 6.67, (1.58913, 61.1)),
        (657.022, 22.84, None),
        (611.381, 1.0, (1.883, 40.8)),  # 40
        (58.046, 3.85, (1.92286, 18.9)),
        (-404.813, 9.41, None),
        (-44.692, 1.0, (1.883, 40.8)),
        (47.466, 3.3, None),
        (58.023, 5.64, (1.51633, 64.1)),  # 45
        (-52.816, 0.15, None),
        (130.273, 5.42, (1.48749, 70.2)),
        (-50.737, 5.41, None),
        (68.955, 2.41, (1.48749, 70.2)),
        (111.123, 6.08, None),  # 50
        (-34.252, 1.3, (1.80518, 25.4)),
        (-50.63, d52, None),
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
