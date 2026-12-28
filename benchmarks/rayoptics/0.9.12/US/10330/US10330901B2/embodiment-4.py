"""US10330901B2/embodiment-4: zoom lens, 13 elements, 4.59 to 36.2 mm, f/1.65 to 5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d25
    1: (4.59, 1.65, 69.4, 50.36, 2.92, 1.79, 8.13),
    2: (10.16, 2.73, 30.4, 31.48, 6.08, 22.49, 3.14),
    3: (36.2, 5.0, 8.46, 3.16, 28.77, 28.12, 3.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.825793, 9.12188e-06, -9.38055e-08, 1.88023e-09, -1.23658e-12),
    11: (0.0, 2.4146e-05, -1.0706e-07, 1.82908e-09, 0.0),
    17: (0.0, -5.13752e-05, 2.11295e-06, -3.19932e-08, 0.0),
    18: (9.82383, -1.42999e-04, 1.1685e-06, -5.19165e-08, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.384, 1.9, (1.91082, 35.3)),  # 1
        (21.286, 7.07, None),
        (52.09, 1.3, (1.59522, 67.7)),
        (15.001, 10.71, None),
        (-46.673, 1.0, (1.59522, 67.7)),  # 5
        (47.874, 0.12, None),
        (32.453, 2.11, (1.99692, 16.4)),
        (65.239, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (22.569, 3.82, (1.88202, 37.2)),  # 10
        (-87.741, 2.14, None),
        (29.118, 2.03, (1.497, 81.5)),
        (-105.176, 0.6, (1.84666, 23.9)),
        (16.837, 0.74, None),
        (27.46, 3.1, (1.497, 81.5)),  # 15
        (-22.933, d16, None),
        (-16.58, 0.5, (1.58313, 59.4)),
        (24.438, 5.3, None),
        (-26.969, 2.53, (1.7725, 49.6)),
        (-15.267, d20, None),  # 20
        (18.113, 4.34, (1.59522, 67.7)),
        (-567.696, 0.11, None),
        (52.031, 3.56, (1.59522, 67.7)),
        (-28.137, 0.7, (1.85478, 24.8)),
        (-173.795, d25, None),  # 25
        (0.0, 1.75, (1.51633, 64.1)),
        (0.0, 0.4, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
