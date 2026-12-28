"""US9250426B2/example-3: zoom lens, 17 elements, 4.32 to 170.55 mm, f/1.65 to 5.6. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d26
    1: (4.32, 1.65, 34.79, 0.5, 29.6, 6.86, 4.83),
    2: (64.11, 5.13, 2.68, 25.93, 4.17, 1.91, 9.79),
    3: (170.55, 5.6, 1.01, 29.4, 0.7, 11.2, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.41886, 4.53385e-05, -3.73336e-07, 9.91428e-11, 2.73869e-11),
    19: (-5.19472, -5.69575e-05, 1.13763e-06, 1.15575e-08, -3.74154e-10),
    25: (-4.6487, 8.09062e-05, -1.01317e-05, -1.19226e-07, 0.0),
    26: (0.0, 1.7091e-04, -1.49125e-05, 5.11242e-08, 0.0),
    30: (-22.0777, -9.66161e-04, 4.40442e-05, -2.03621e-06, 6.0177e-08),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.318, 1.3, (2.00069, 25.5)),  # 1
        (36.09, 5.65, (1.43875, 94.9)),
        (615.719, 0.1, None),
        (40.208, 3.31, (1.57424, 71.3)),
        (130.202, 0.1, None),  # 5
        (30.004, 3.39, (1.59522, 67.7)),
        (84.292, d7, None),
        (64.552, 0.45, (2.001, 29.1)),
        (6.402, 3.08, None),
        (-29.516, 1.54, (1.95906, 17.5)),  # 10
        (-11.005, 0.4, (2.001, 29.1)),
        (30.958, 0.1, None),
        (14.236, 2.35, (1.95906, 17.5)),
        (-27.994, 0.4, (1.99851, 29.5)),
        (42.469, d15, None),  # 15
        (14.891, 2.85, (1.76802, 49.2)),
        (-87732.959, 1.0, None),
        (0.0, 1.5, None),  # 18: stop
        (24.274, 1.15, (1.55332, 71.7)),
        (86.77, 0.6, (2.00108, 25.5)),  # 20
        (22.15, d21, None),
        (20.578, 2.18, (1.497, 81.5)),
        (-30.515, 0.5, (1.9738, 20.2)),
        (250.872, 0.1, None),
        (22.341, 2.21, (1.76802, 49.2)),  # 25
        (-21.274, d26, None),
        (-17.195, 0.5, (2.001, 29.1)),
        (11.648, 1.45, None),
        (21.034, 1.5, (1.82115, 24.1)),
        (-15.279, 0.5, None),  # 30
        (0.0, 2.2, (1.516, 64.2)),
        (0.0, 3.89, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
