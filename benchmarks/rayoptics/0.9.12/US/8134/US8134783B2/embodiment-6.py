"""US8134783B2/embodiment-6: zoom lens, 15 elements, 24.9 to 102.02 mm, f/3.62 to 5.82. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d28
    1: (24.9, 3.62, 40.98, 1.4, 11.05, 1.43, 12.56, 38.5),
    2: (57.31, 4.91, 20.68, 19.07, 4.86, 8.8, 5.18, 46.21),
    3: (102.02, 5.82, 11.97, 30.1, 1.49, 12.79, 1.19, 51.35),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    27: (0.0, 1.46741e-05, -1.27914e-05, 0.0, 2.89752e-09, 0.0, -8.58172e-11, 0.0, 2.69813e-13),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.999, 2.0, (1.8466, 23.4)),  # 1
        (47.046, 7.1, (1.6516, 58.5)),
        (420.921, 0.15, None),
        (41.785, 4.57, (1.7725, 49.6)),
        (98.031, d5, None),  # 5
        (59.864, 1.2, (1.8061, 40.9)),
        (11.552, 4.9, None),
        (-59.265, 1.1, (1.804, 46.6)),
        (27.044, 0.12, None),
        (19.461, 3.6, (1.84666, 23.8)),  # 10
        (-43.915, 0.34, None),
        (-32.736, 1.1, (1.83481, 42.7)),
        (85.194, d13, None),
        (0.0, 0.54, None),  # 14: stop
        (25.01, 1.1, (1.84666, 23.8)),  # 15
        (14.218, 3.5, (1.51633, 64.1)),
        (-103.599, 0.15, None),
        (38.687, 2.3, (1.713, 53.9)),
        (-45.619, d19, None),
        (-32.294, 3.1, (1.80518, 25.4)),  # 20
        (-16.435, 1.2, (1.804, 46.6)),
        (172.236, d22, None),
        (49.504, 6.9, (1.48749, 70.2)),
        (-28.249, 0.15, None),
        (70.619, 5.0, (1.60311, 60.6)),  # 25
        (-41.413, 3.29, None),
        (-27.525, 1.5, (1.84666, 23.8)),
        (-336.482, d28, None),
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
