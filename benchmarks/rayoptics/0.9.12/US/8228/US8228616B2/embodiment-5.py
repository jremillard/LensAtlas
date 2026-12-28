"""US8228616B2/embodiment-5: zoom lens, 17 elements, 4.23 to 6.06 mm, f/1.66 to 1.72. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.23, 1.66, 35.63, 0.86, 48.35, 12.58, 5.91),
    2: (22.82, 2.34, 7.56, 35.06, 14.15, 8.93, 9.57),
    3: (75.72, 2.88, 2.29, 46.46, 2.75, 11.75, 6.75),
    4: (7.78, 1.81, 21.26, 16.82, 32.39, 11.12, 7.37),
    5: (42.69, 2.65, 4.06, 41.9, 7.31, 9.05, 9.45),
    6: (6.06, 1.72, 26.55, 10.89, 38.31, 11.73, 6.77),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-20.9315, 0.0, 1.06195e-04, 0.0, -8.10904e-07, 0.0, 7.6013e-09, 0.0, 3.21857e-12, 0.0, -2.83689e-13),
    23: (2.10328, 2.06948e-05, 0.0, -1.91231e-06, 0.0, -8.0734e-10, 0.0, 1.89205e-10, 0.0, -1.20487e-12, 0.0),
    24: (-4.75167, 8.42353e-07, 0.0, -3.97374e-06, 0.0, 2.93971e-08, 0.0, -1.04352e-10, 0.0, 0.0, 0.0),
    28: (0.0942037, 0.0, 1.84021e-05, 0.0, -2.55342e-07, 0.0, 3.04586e-09, 0.0, 1.12969e-11, 0.0, 0.0),
    29: (-6.51874, 0.0, 3.0939e-05, 0.0, -2.3888e-07, 0.0, 3.1927e-09, 0.0, 1.17773e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (279.602, 3.2, (1.84666, 23.9)),  # 1
        (78.619, 1.8, None),
        (103.422, 7.85, (1.59319, 67.9)),
        (-481.133, 0.2, None),
        (58.971, 8.6, (1.497, 81.5)),  # 5
        (500.86, 0.2, None),
        (54.232, 4.55, (1.83481, 42.7)),
        (110.949, d8, None),
        (68.002, 1.15, (2.00069, 25.5)),
        (10.98, 3.85, None),  # 10
        (125.053, 1.0, (1.85135, 40.1)),
        (29.719, 2.67, None),
        (-26.734, 0.85, (1.7725, 49.6)),
        (41.825, 0.84, None),
        (31.046, 3.1, (1.94595, 18)),  # 15
        (-54.861, d16, None),
        (0.0, 2.73, None),  # 17: stop
        (89.46, 0.8, (1.883, 40.8)),
        (15.461, 4.2, (1.84666, 23.9)),
        (-25.269, 0.14, None),  # 20
        (-22.185, 0.8, (2.0033, 28.3)),
        (66.393, 4.75, None),
        (46.529, 3.6, (1.58313, 59.4)),
        (-26.933, 0.2, None),
        (-203.745, 2.0, (1.48749, 70.2)),  # 25
        (-34.732, 0.8, (1.80518, 25.4)),
        (-229.502, d27, None),
        (30.58, 3.6, (1.58313, 59.4)),
        (-48.48, 0.2, None),
        (90.028, 0.9, (1.92286, 18.9)),  # 30
        (28.776, 3.5, (1.51633, 64.1)),
        (-37.052, d32, None),
        (0.0, 0.8, (1.5242, 60)),
        (0.0, 2.43, (1.544, 70)),
        (0.0, 1.5, None),  # 35
        (0.0, 20.0, (1.58913, 61.1)),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, 0.5, None),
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
