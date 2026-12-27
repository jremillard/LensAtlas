"""US8014079B2/table-20: zoom lens, 9 elements, 4.615 to 43.076 mm, f/3.61 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6153, 3.60552, 40.1883, 0.3093, 14.1863, 7.0504, 2.5432, 0.91359),
    2: (14.1102, 5.07671, None, 7.162, 4.4186, 10.3714, 7.247, 0.942973),
    3: (43.0756, 6.10243, None, 17.3053, 1.1242, 18.6596, 4.7988, 0.991406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.25308e-06, -1.22493e-08, 5.15824e-12),
    9: (0.0, -6.10967e-05, 3.19013e-06, 1.35922e-08),
    13: (0.0, -2.14168e-03, -1.10355e-04, -1.28631e-05),
    16: (0.0, -9.54847e-05, 6.90485e-07, 1.09447e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.1019, 0.1, (1.84666, 23.8)),  # 1
        (13.0929, 3.6254, (1.58332, 59.1)),
        (-1065.7853, d3, None),
        (39.9758, 0.1, (1.8047, 41)),
        (4.6537, 2.8034, None),  # 5
        (-12.2324, 0.1, (1.74993, 45.4)),
        (19.133, 0.1311, None),
        (12.1216, 0.9274, (1.99537, 20.7)),
        (-138.8671, d9, None),
        (0.0, 0.4, None),  # 10: stop
        (4.4574, 2.0564, (1.51742, 52.1)),
        (-18.9781, 0.436, None),
        (6.9066, 0.9729, (1.684, 31.3)),
        (36.2692, 0.1, (1.99537, 20.7)),
        (5.3185, d15, None),  # 15
        (8.9958, 1.4066, (1.5161, 63.4)),
        (32.2876, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
