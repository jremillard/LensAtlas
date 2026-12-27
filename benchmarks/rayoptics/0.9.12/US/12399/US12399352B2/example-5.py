"""US12399352B2/example-5: zoom lens, 14 elements, 18.5 to 58.92 mm, f/4.12 to 6.48. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22, d24, d26
    1: (18.5, 4.12, 49.09, 0.52, 35.49, 3.04, 4.99, 2.4, 24.47),
    2: (35.02, 5.39, None, 11.91, 13.46, 2.21, 5.82, 20.7, 23.18),
    3: (58.92, 6.48, None, 26.34, 1.34, 0.6, 7.42, 26.66, 37.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 7.20389e-06, 6.1251e-07, -8.74905e-09, 4.44564e-11),
    24: (0.0, 1.20516e-05, 3.59941e-07, -4.10774e-09, 1.22521e-11),
}  # fmt: skip


def rows(d3, d11, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.063, 1.5, (1.7783, 23.9)),  # 1
        (56.087, 5.67, (1.72916, 54.7)),
        (207.626, d3, None),
        (166.987, 1.5, (1.8707, 40.7)),
        (19.406, 6.48, None),  # 5
        (93.194, 1.3, (1.755, 52.3)),
        (24.593, 7.15, None),
        (-38.893, 1.2, (1.497, 81.6)),
        (72.839, 0.25, None),
        (44.017, 6.04, (1.8919, 37.1)),  # 10
        (-67.133, d11, None),
        (-479.567, 2.43, (1.59282, 68.6)),
        (-50.771, 2.66, None),
        (0.0, 0.9, None),  # 14: stop
        (26.572, 4.02, (1.55032, 75.5)),  # 15
        (-18.947, 1.0, (1.755, 52.3)),
        (-104.111, 5.33, None),
        (34.297, 1.0, (1.8707, 40.7)),
        (13.696, 4.83, (1.5941, 60.5)),
        (-45.111, d20, None),  # 20
        (41.785, 1.2, (1.8707, 40.7)),
        (17.825, d22, None),
        (-51.718, 2.5, (1.5311, 55.9)),
        (-44.013, d24, None),
        (-48.971, 4.14, (1.51742, 52.2)),  # 25
        (-30.063, d26, None),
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
