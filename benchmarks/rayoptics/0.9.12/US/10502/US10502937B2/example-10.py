"""US10502937B2/example-10: zoom lens, 13 elements, 3.956 to 54.221 mm, f/1.64 to 3.65. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.956, 1.637, 45.65, 0.879, 45.78, 22.839, 2.103, 3.599, 3.367879),
    2: (14.544, 2.69, None, 25.222, 21.437, 7.296, 5.663, 15.582, 3.36738),
    3: (54.221, 3.646, None, 45.336, 1.323, 1.287, 19.451, 7.803, 3.368206),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 5.3488e-05, -8.0252e-07, 1.7751e-09),
    9: (0.0, -3.0539e-06, -9.1055e-07, 4.081e-09),
    13: (0.0, -2.3097e-06, 1.8119e-08, -1.2268e-11),
    14: (0.0, 2.7548e-05, 0.0, 0.0),
    20: (0.0, -6.8488e-05, -5.5672e-08, 1.9498e-09),
    21: (0.0, 1.277e-05, 2.6558e-23, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.417, 1.4, (1.85478, 24.8)),  # 1
        (46.016, 6.2, (1.497, 81.54)),
        (180.0, 0.242, None),
        (53.525, 4.36, (1.7725, 49.6)),
        (257.344, d5, None),  # 5
        (156.973, 0.836, (1.83481, 42.71)),
        (10.6, 6.576, None),
        (-21.718, 0.8, (1.85135, 40.1)),
        (37.963, 3.485, None),
        (152.99, 2.85, (2.00069, 25.46)),  # 10
        (-33.7, d11, None),
        (0.0, d12, None),  # 12: stop
        (17.74, 4.255, (1.8061, 40.88)),
        (885.283, 4.794, None),
        (28.326, 1.156, (1.85478, 24.8)),  # 15
        (9.441, 5.689, (1.497, 81.54)),
        (-32.954, d17, None),
        (-1200.813, 0.6, (1.51633, 64.14)),
        (10.811, d19, None),
        (16.0, 3.972, (1.58313, 59.38)),  # 20
        (-32.0, 1.332, None),
        (89.056, 0.686, (1.91082, 35.25)),
        (10.759, 5.937, (1.59282, 68.63)),
        (-16.687, 1.095, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, d26, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
