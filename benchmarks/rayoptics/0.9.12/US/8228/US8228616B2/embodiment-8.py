"""US8228616B2/embodiment-8: zoom lens, 17 elements, 4.13 to 82.63 mm, f/1.66 to 2.88. RayOptics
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
    1: (4.13, 1.66, 36.24, 1.21, 48.58, 15.21, 5.87),
    2: (17.19, 2.34, 10.0, 27.33, 14.55, 11.51, 9.57),
    3: (82.63, 2.88, 2.1, 42.23, 2.9, 15.85, 5.24),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-6.23058, 0.0, 5.19381e-05, 0.0, -1.26459e-07, 0.0, 9.77636e-10, 0.0, 6.26993e-12, 0.0, -6.55827e-14),
    23: (4.17514, 2.14981e-05, 0.0, -2.24947e-06, 0.0, 4.4391e-09, 0.0, 1.97074e-10, 0.0, -1.24453e-12, 0.0),
    24: (-4.08456, -5.05858e-06, 0.0, -3.17133e-06, 0.0, 1.83882e-08, 0.0, -2.77282e-13, 0.0, 0.0, 0.0),
    28: (-0.169139, 0.0, 5.39779e-06, 0.0, -1.3734e-07, 0.0, 7.9725e-10, 0.0, 4.40405e-12, 0.0, 0.0),
    29: (-8.67804, 0.0, 1.2287e-05, 0.0, -1.40391e-07, 0.0, 1.09961e-09, 0.0, 2.79043e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (219.039, 3.0, (1.84666, 23.9)),  # 1
        (71.465, 1.24, None),
        (87.811, 7.87, (1.59319, 67.9)),
        (-605.893, 0.2, None),
        (53.996, 8.61, (1.497, 81.5)),  # 5
        (533.542, 0.2, None),
        (50.493, 4.55, (1.83481, 42.7)),
        (96.26, d8, None),
        (141.304, 1.15, (2.00069, 25.5)),
        (11.445, 3.76, None),  # 10
        (119.51, 1.0, (1.864, 40.6)),
        (24.011, 2.71, None),
        (-36.665, 0.85, (1.7725, 49.6)),
        (36.883, 1.02, None),
        (29.528, 3.1, (1.94595, 18)),  # 15
        (-60.674, d16, None),
        (0.0, 2.73, None),  # 17: stop
        (100.31, 0.8, (1.883, 40.8)),
        (14.643, 4.2, (1.84666, 23.9)),
        (-24.417, 0.12, None),  # 20
        (-21.969, 0.8, (2.0033, 28.3)),
        (62.953, 4.75, None),
        (47.261, 3.6, (1.58313, 59.4)),
        (-26.076, 0.2, None),
        (-153.682, 2.0, (1.48749, 70.2)),  # 25
        (-31.652, 0.8, (1.80518, 25.4)),
        (-151.624, d27, None),
        (31.731, 3.6, (1.58313, 59.4)),
        (-44.433, 0.2, None),
        (82.343, 0.9, (1.92286, 18.9)),  # 30
        (27.717, 3.5, (1.51633, 64.1)),
        (-38.886, d32, None),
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
