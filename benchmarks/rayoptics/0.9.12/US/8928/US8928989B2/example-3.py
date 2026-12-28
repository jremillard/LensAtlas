"""US8928989B2/example-3: zoom lens, 13 elements, 4.63 to 43.99 mm, f/3.2 to 6.07. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d16, d23, d25, d27, d31
    1: (4.63, 3.2, 35.75, 0.76, 4.68, 9.29, 4.53, 0.99, 4.17, 7.77, 0.497324),
    2: (16.85, 4.93, 12.95, 10.23, 1.58, 3.87, 2.06, 8.89, 8.69, 3.25, 0.472549),
    3: (43.99, 6.07, 5.03, 16.37, 1.09, 0.47, 0.31, 14.04, 9.38, 2.56, 0.440436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.03449e-04, 3.7925e-06, -3.86219e-07, 7.81047e-09),
    17: (-0.495493, -4.59098e-05, -1.91545e-06, 2.21486e-08, 0.0),
    18: (-39.7025, -6.69292e-05, 0.0, 0.0, 0.0),
    26: (0.0, -6.32748e-05, -3.51836e-07, 9.47021e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d16, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.542, 1.2, (1.84666, 23.8)),  # 1
        (20.001, 3.8, (1.603, 65.4)),
        (82.748, 0.1, None),
        (22.033, 2.4, (1.7725, 49.6)),
        (76.484, d5, None),  # 5
        (132.635, 1.15, (1.85135, 40.1)),
        (5.824, 3.4, None),
        (-11.841, 0.65, (1.883, 40.8)),
        (26.152, 0.15, None),
        (17.002, 2.25, (1.92286, 18.9)),  # 10
        (-26.285, d11, None),
        (0.0, 7.0, (1.883, 40.8)),
        (0.0, 0.8, None),
        (-26.364, 0.65, (1.64, 60.1)),
        (-52.757, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (9.151, 2.1, (1.55332, 71.7)),
        (-32.063, 2.14, None),
        (12.779, 0.65, (1.84666, 23.8)),
        (7.785, 1.39, None),  # 20
        (14.743, 2.5, (1.51633, 64.1)),
        (-7.948, 0.65, (1.883, 40.8)),
        (-14.33, d23, None),
        (-59.86, 0.75, (1.60311, 60.6)),
        (11.721, d25, None),  # 25
        (12.799, 3.15, (1.5067, 70.5)),
        (-18.021, d27, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 1.5, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
