"""US8130451B2/embodiment-4: zoom lens, 14 elements, 1.8 to 103.61 mm, f/1.85 to 5. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20, d25
    1: (1.8, 1.85, 33.69, 1.2, 20.95, 0.8, 6.65, 7.06),
    2: (5.24, 2.15, 12.89, 10.3, 8.7, 2.24, 5.59, 9.05),
    3: (18.92, 2.63, 3.63, 17.88, 3.05, 2.35, 2.01, 11.84),
    4: (40.79, 2.19, 1.68, 21.81, 1.6, 1.61, 4.53, 8.95),
    5: (103.61, 5.0, 0.66, 23.51, 1.19, 1.16, 10.95, 2.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.476082, -1.56211e-04, -4.12033e-06, 0.0, 0.0),
    21: (-2.02715, -1.74932e-04, 5.66784e-06, -7.5432e-07, 3.31401e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.285, 1.6, (1.8061, 33.3)),  # 1
        (25.643, 6.16, (1.497, 81.5)),
        (-153.236, 0.15, None),
        (27.371, 2.86, (1.618, 63.3)),
        (82.833, 0.15, None),  # 5
        (23.411, 2.51, (1.618, 63.3)),
        (67.351, d7, None),
        (34.412, 0.5, (1.883, 40.8)),
        (3.914, 3.2, None),
        (-17.522, 0.5, (1.87273, 25.5)),  # 10
        (14.013, 0.2, None),
        (8.147, 3.52, (1.84666, 23.9)),
        (-7.773, 0.5, (1.7725, 49.6)),
        (22.15, d14, None),
        (0.0, 0.84, None),  # 15: stop
        (17.984, 1.8, (1.48749, 70.2)),
        (-8.568, d17, None),
        (-8.138, 0.5, (1.883, 40.8)),
        (24.75, 1.42, (1.68553, 29.7)),
        (-15.648, d20, None),  # 20
        (14.366, 1.58, (1.58313, 59.4)),
        (-22.475, 0.15, None),
        (-556.537, 0.55, (1.92286, 18.9)),
        (15.256, 1.6, (1.80295, 47.2)),
        (-17.136, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 2.88, None),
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
