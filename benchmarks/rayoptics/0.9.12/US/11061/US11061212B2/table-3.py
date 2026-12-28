"""US11061212B2/table-3: zoom lens, 28 elements, 4.5 to 65 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32
    1: (4.5, 1.9, 50.74, 0.64, 38.43, 14.39),
    2: (13.78, 1.9, 21.76, 27.64, 8.85, 16.97),
    3: (65.0, 2.8, 4.84, 43.75, 8.99, 0.72),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-1.17228, 1.442e-07, -2.17647e-07, 1.526e-09, -8.18092e-11, 1.692e-12, 1.16024e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d29, d32):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.499, 2.5, (1.7725, 49.6)),  # 1
        (34.36, 22.05, None),
        (8268.103, 1.8, (1.48116, 80.2)),
        (47.365, 17.25, None),
        (-67.144, 1.7, (1.95375, 32.3)),  # 5
        (-5299.833, 0.2, None),
        (184.647, 11.68, (1.78472, 25.7)),
        (-73.766, 0.61, None),
        (-112.95, 4.49, (1.59522, 67.7)),
        (-69.725, 6.31, None),  # 10
        (-139.392, 11.88, (1.43875, 94.9)),
        (-43.082, 1.65, (1.85478, 24.8)),
        (-60.506, 0.14, None),
        (93.651, 1.65, (1.83403, 37.2)),
        (55.134, 18.47, (1.43875, 94.9)),  # 15
        (-64.585, 0.2, None),
        (65.604, 6.07, (1.43387, 95.1)),
        (253.492, 0.2, None),
        (41.521, 4.91, (1.43875, 94.9)),
        (62.97, d20, None),  # 20
        (28.093, 0.8, (1.95375, 32.3)),
        (13.62, 3.5, None),
        (62.666, 0.8, (1.883, 40.8)),
        (23.579, 3.01, None),
        (-158.173, 3.81, (1.80518, 25.4)),  # 25
        (-12.556, 0.85, (1.883, 40.8)),
        (178.779, 2.8, None),
        (30.531, 1.98, (1.64769, 33.8)),
        (162.946, d29, None),
        (-23.324, 0.8, (1.734, 51.5)),  # 30
        (57.126, 1.84, (1.8081, 22.8)),
        (-114.921, d32, None),
        (0.0, 1.33, None),  # 33: stop
        (-922.38, 2.62, (1.67003, 47.2)),
        (-55.466, 0.16, None),  # 35
        (-1696.658, 2.13, (1.62041, 60.3)),
        (-90.377, 0.16, None),
        (166.218, 6.36, (1.51633, 64.1)),
        (-28.453, 1.0, (1.883, 40.8)),
        (-58.984, 28.0, None),  # 40
        (56.175, 6.47, (1.56732, 42.8)),
        (-51.009, 2.03, None),
        (-112.172, 1.0, (1.883, 40.8)),
        (22.128, 8.69, (1.48749, 70.2)),
        (-86.773, 0.36, None),  # 45
        (561.927, 8.6, (1.497, 81.5)),
        (-19.149, 1.0, (1.883, 40.8)),
        (-51.081, 0.29, None),
        (89.796, 8.78, (1.497, 81.5)),
        (-30.885, 4.16, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 4.96, None),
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
