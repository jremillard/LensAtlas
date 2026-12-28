"""US8432623B2/example-4: zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.8, 3.4, 43.65, 15.1, 1.83, 2.44),
    2: (10.5, 5.41, None, 4.94, 7.2, 2.51),
    3: (23.06, 6.0, None, 0.15, 19.11, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.26556e-04, -2.18462e-06, 3.61581e-11, 0.0),
    2: (-1.303, 3.96923e-04, 7.35544e-06, -2.18655e-07, 0.0),
    6: (0.0, -8.6462e-05, 3.83219e-05, 8.35946e-07, 0.0),
    8: (0.0, 7.98456e-04, 1.48016e-04, 5.27245e-06, 0.0),
    11: (0.0, 1.38587e-03, -2.08311e-04, 3.36686e-05, 0.0),
    13: (0.0, 8.52767e-05, 2.2773e-07, 2.01575e-07, -8.87672e-09),
    14: (0.0, 1.5e-04, -3e-06, 0.0, 0.0),
    15: (0.0, -5.55867e-04, -5.89059e-05, 1.54365e-06, 0.0),
    16: (0.0, 1.85833e-04, -1.66266e-04, 1.12858e-05, -2.90326e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.477, 0.85, (1.85135, 40.1)),  # 1
        (6.176, 1.3, None),
        (10.359, 1.8, (2.0018, 19.3)),
        (29.108, d4, None),
        (0.0, 0.0, None),  # 5
        (4.947, 1.5, (1.85135, 40.1)),
        (21.566, 0.8, (1.902, 25.1)),
        (6.291, 0.3, None),
        (6.686, 1.46, (2.00069, 25.46)),
        (4.056, 1.7, (1.497, 81.54)),  # 10
        (-23.182, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-100.0, 3.02, (1.8044, 39.59)),
        (-14.045, d14, None),
        (-9.8, 0.85, (1.497, 81.61)),  # 15
        (-69.166, 0.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
