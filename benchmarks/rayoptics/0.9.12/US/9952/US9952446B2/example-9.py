"""US9952446B2/example-9: zoom lens, 13 elements, 17.17 to 98.94 mm, f/1.85 to 2.85. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d19, d22
    1: (17.17, 1.85, 9.91, 2.5, 20.85, 2.93, 5.56),
    2: (47.77, 1.99, 3.59, 15.33, 8.02, 5.44, 3.05),
    3: (98.94, 2.85, 1.74, 21.94, 1.41, 1.44, 7.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.400247, -2.43161e-05, 4.87333e-07, -1.08928e-09, 4.32493e-11),
    15: (0.0, 1.06761e-04, 1.29298e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d19, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.266, 4.87, (1.48749, 70.2)),  # 1
        (-158.537, 0.15, None),
        (25.379, 5.14, (1.497, 81.5)),
        (69.178, 6.67, None),
        (18.105, 4.92, (1.497, 81.5)),  # 5
        (134.757, 1.0, (1.834, 37.2)),
        (15.451, d7, None),
        (63.958, 0.6, (1.91082, 35.3)),
        (10.018, 3.14, None),
        (-10.137, 0.5, (1.60311, 60.6)),  # 10
        (17.195, 1.53, (1.85478, 24.8)),
        (-36.505, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (11.002, 4.11, (1.6935, 53.2)),
        (-46.11, 1.45, None),  # 15
        (24.771, 0.6, (1.85478, 24.8)),
        (7.523, 0.19, None),
        (7.884, 4.49, (1.48749, 70.2)),
        (-22.795, d19, None),
        (74.207, 1.42, (1.94595, 18)),  # 20
        (-28.01, 0.5, (1.91082, 35.3)),
        (12.182, d22, None),
        (14.563, 1.5, (1.64769, 33.8)),
        (-158.335, 2.05, None),
        (0.0, 2.34, (1.51633, 64.1)),  # 25
        (0.0, 3.2, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
