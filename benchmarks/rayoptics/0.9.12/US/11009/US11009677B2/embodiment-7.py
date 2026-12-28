"""US11009677B2/embodiment-7: zoom lens, 13 elements, 5.18 to 128.96 mm, f/1.65 to 3.71. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23
    1: (5.18, 1.65, 37.7, 0.6, 33.38, 8.79, 2.45, 2.39),
    2: (41.9, 3.3, 5.45, 26.66, 7.32, 3.03, 7.52, 3.08),
    3: (128.96, 3.71, 1.78, 33.18, 0.8, 0.6, 2.45, 10.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.987665, 3.94454e-05, -3.09449e-08, 2.03771e-09, -7.24252e-12),
    16: (0.0, -3.09846e-06, 6.81675e-08, 0.0, 0.0),
    20: (-0.94077, 9.88095e-05, 7.56724e-06, -4.15844e-07, 1.76028e-08),
    21: (240.133, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.16, 1.5, (1.85478, 24.8)),  # 1
        (32.965, 7.5, (1.497, 81.5)),
        (-1305.133, 0.15, None),
        (34.455, 4.46, (1.83481, 42.7)),
        (135.811, d5, None),  # 5
        (89.237, 0.9, (1.83481, 42.7)),
        (8.883, 4.89, None),
        (142.704, 0.7, (1.83481, 42.7)),
        (38.57, 1.78, None),
        (-27.066, 0.65, (1.7725, 49.6)),  # 10
        (38.265, 0.15, None),
        (22.543, 2.03, (1.95906, 17.5)),
        (47210.091, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.894, 4.71, (1.58313, 59.4)),  # 15
        (207.513, 4.82, None),
        (11.19, 0.6, (1.85478, 24.8)),
        (6.022, 3.58, (1.48749, 70.2)),
        (9.804, 2.58, None),
        (7.319, 1.95, (1.4971, 81.6)),  # 20
        (74.332, d21, None),
        (-67.779, 0.5, (1.834, 37.2)),
        (10.823, d23, None),
        (15.858, 2.69, (1.64769, 33.8)),
        (-22.191, 2.25, None),  # 25
        (0.0, 1.72, (1.51633, 64.1)),
        (0.0, 2.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
