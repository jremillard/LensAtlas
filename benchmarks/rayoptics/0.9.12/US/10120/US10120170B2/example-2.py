"""US10120170B2/example-2: zoom lens, 14 elements, 9.09 to 38.79 mm, f/2.03 to 2.58. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d18, d22
    1: (9.09, 2.03, 35.45, 0.31, 23.66, 5.18, 4.89, 2.02),
    2: (12.48, 2.17, 31.51, 0.31, 14.05, 6.19, 5.22, 4.74),
    3: (38.79, 2.58, 11.5, 14.87, 1.13, 5.97, 16.98, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.4114e-06, 5.57684e-08, -3.27125e-09, 1.93183e-11),
    15: (0.0, 1.38941e-04, 8.79835e-07, -6.39494e-10, 1.22023e-10),
    21: (0.0, -6.11525e-05, 3.48246e-08, 1.95888e-09, -2.03717e-11),
}  # fmt: skip


def rows(d3, d9, d15, d18, d22):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.46, 0.9, (1.95906, 17.5)),  # 1
        (22.075, 3.99, (1.83481, 42.7)),
        (173.492, d3, None),
        (116.516, 0.65, (1.7725, 49.6)),
        (10.448, 4.61, None),  # 5
        (-27.237, 0.5, (1.7725, 49.5)),
        (37.051, 0.1, None),
        (26.969, 1.39, (1.95906, 17.5)),
        (179.793, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (13.213, 2.93, (1.72916, 54.7)),
        (398.246, 1.57, None),
        (68.201, 0.55, (1.72047, 34.7)),
        (9.492, 2.4, (1.72903, 54)),
        (26.465, d15, None),  # 15
        (25.168, 4.1, (1.497, 81.5)),
        (-9.923, 0.65, (1.834, 37.2)),
        (-14.411, d18, None),
        (-18.511, 0.65, (1.7495, 35.3)),
        (34.889, 0.2, None),  # 20
        (16.937, 3.54, (1.7725, 49.5)),
        (-33.704, d22, None),
        (-27.553, 2.46, (1.84666, 23.9)),
        (-13.171, 0.75, (1.762, 40.1)),
        (166.77, 3.57, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
