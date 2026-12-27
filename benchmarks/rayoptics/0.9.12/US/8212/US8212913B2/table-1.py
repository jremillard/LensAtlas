"""US8212913B2/table-1: zoom lens, 12 elements, 4.753 to 82.497 mm, f/2.92 to 4.53. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21
    1: (4.7534, 2.92069, 38.5536, 0.6, 29.4567, 7.529, 4.9408),
    2: (33.0021, 3.3675, None, 25.2043, 3.5367, 7.2346, 11.1907),
    3: (82.4966, 4.53189, None, 31.3189, 2.1, 21.4185, 2.7891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.16837e-04, -1.16027e-05, 8.19383e-08, -2.99586e-10),
    9: (0.0, 4.51155e-04, -1.23854e-05, 5.73288e-08, 3.35789e-10),
    16: (0.0, -3.72625e-04, -6.48765e-07, -6.94633e-07, 2.0991e-08),
    19: (0.0, -1.42065e-05, 1.20467e-06, -1.00763e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.64325, 1.0, (1.84666, 23.8)),  # 1
        (31.58521, 5.261, (1.497, 81.6)),
        (-1061.17596, 0.15, None),
        (29.08415, 3.1209, (1.62299, 58.1)),
        (72.43838, d5, None),  # 5
        (59.37976, 0.7, (1.883, 40.8)),
        (7.29817, 4.3028, None),
        (-21.73416, 0.55, (1.66547, 55.2)),
        (21.59312, 0.8334, None),
        (16.27273, 2.0, (1.847, 23.8)),  # 10
        (-94.63452, 0.55, (1.67839, 56.4)),
        (150.58846, d12, None),
        (0.0, 0.9625, None),  # 13: stop
        (8.63264, 1.7591, (1.6968, 55.5)),
        (79.68736, 2.5038, None),  # 15
        (10.86684, 1.4576, (1.66547, 55.2)),
        (-34.20392, 0.4492, (1.71736, 29.5)),
        (7.0686, d18, None),
        (14.22294, 2.8874, (1.60602, 57.4)),
        (-10.4912, 0.5498, (1.68893, 31.2)),  # 20
        (-38.38846, d21, None),
        (0.0, 1.466, (1.5168, 64.2)),
        (0.0, 0.87, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
