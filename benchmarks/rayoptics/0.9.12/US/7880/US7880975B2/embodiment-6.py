"""US7880975B2/embodiment-6: zoom lens, 13 elements, 4.92 to 126.95 mm, f/2.51 to 5.62. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d11, d16, d19, d22
    1: (4.92, 2.51, 37.9, 0.94, 21.49, 9.83, 2.59, 1.58, 5.76),
    2: (11.85, 3.51, 17.91, 10.98, 15.34, 2.69, 7.43, 1.18, 7.85),
    3: (126.95, 5.62, 1.73, 29.22, 0.68, 1.07, 4.86, 18.44, 0.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.0241603, -8.76099e-07, -1.50853e-09, 6.91363e-13, -3.33549e-15),
    6: (98.1564, -7.71852e-05, 7.31146e-06, -1.1898e-07, 7.21908e-10),
    7: (0.748559, -3.19709e-04, 3.32702e-06, 1.95375e-07, -6.86119e-09),
    12: (-1.17003, 2.64991e-04, 2.54344e-06, -2.45797e-08, -1.84054e-09),
    14: (-192.304, 2.4645e-04, -1.44708e-05, 5.51061e-07, 1.28868e-09),
    20: (3.56498, -9.1656e-05, -1.44839e-06, 4.03677e-08, -9.21119e-10),
}  # fmt: skip


def rows(d5, d10, d11, d16, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.187, 1.7, (1.84666, 23.9)),  # 1
        (36.821, 5.65, (1.43875, 95)),
        (-712.478, 0.1, None),
        (29.655, 5.14, (1.618, 63.3)),
        (269.732, d5, None),  # 5
        (-85.922, 1.0, (2.0033, 28.3)),
        (9.077, 3.5, None),
        (-20.738, 0.9, (1.62041, 60.3)),
        (13.702, 1.97, (1.92286, 18.9)),
        (-127.93, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (7.222, 3.43, (1.801, 35)),
        (-617.888, 0.7, None),
        (41.286, 0.6, (2.0033, 28.3)),
        (4.543, 2.76, (1.497, 81.5)),  # 15
        (0.0, d16, None),
        (-84.499, 0.5, (1.60738, 56.8)),
        (37.497, 1.0, (1.84666, 23.8)),
        (48.818, d19, None),
        (17.738, 3.05, (1.83481, 42.7)),  # 20
        (-10.514, 0.5, (1.84666, 23.9)),
        (-42.554, d22, None),
        (0.0, 0.75, (1.51633, 64.1)),
        (0.0, 2.82, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
