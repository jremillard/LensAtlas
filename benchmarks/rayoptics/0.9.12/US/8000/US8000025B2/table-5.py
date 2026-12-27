"""US8000025B2/table-5: zoom lens, 12 elements, 4.343 to 48.624 mm, f/3.32 to 5.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3435, 3.32176, 42.1252, 0.3325, 15.6779, 3.7027, 4.0398, 0.885036),
    2: (13.8635, 4.29281, None, 9.1692, 5.032, 3.3848, 8.6464, 0.878775),
    3: (48.6242, 5.09761, None, 18.9873, 1.0, 12.5529, 2.7587, 0.880962),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.248612, -1.72469e-03, -2.47114e-04, 8.90838e-05, -3.12229e-05, 5.32264e-06, -4.63452e-07, 1.59112e-08),
    20: (0.0, -8.09583e-04, 7.87583e-05, -9.48222e-06, 1.69233e-07, 1.30664e-08, -4.30331e-10, 0.0),
    21: (0.0, -8.68096e-04, 8.93558e-05, -1.40719e-05, 7.56809e-07, -2.21847e-08, 3.91923e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.967, 0.75, (1.84666, 23.8)),  # 1
        (19.761, 0.01, (1.56732, 42.8)),
        (19.761, 2.87, (1.497, 81.6)),
        (113.143, 0.15, None),
        (20.523, 2.172, (1.72916, 54.7)),  # 5
        (66.072, d6, None),
        (42.984, 0.4, (1.883, 40.8)),
        (5.24, 2.873, None),
        (-26.743, 0.4, (1.72916, 54.7)),
        (11.797, 0.414, None),  # 10
        (9.876, 1.611, (1.92286, 20.9)),
        (49.9, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.351, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.178, 1.399, (1.80359, 40.8)),
        (26.898, 0.01, (1.56732, 42.8)),
        (26.898, 0.4, (1.84666, 23.8)),
        (5.128, d19, None),
        (11.581, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
