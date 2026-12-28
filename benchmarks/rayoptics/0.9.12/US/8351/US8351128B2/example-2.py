"""US8351128B2/example-2: zoom lens, 6 elements, 5.13 to 16.31 mm, f/2.88 to 5.27. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (5.13, 2.88, 33.54, 13.1, 4.21, 3.86),
    2: (12.58, 4.48, 17.11, 3.21, 11.86, 3.85),
    3: (20.04, 6.07, 10.94, 0.68, 19.5, 3.85),
    4: (8.86, 3.68, 21.56, 6.08, 8.03, 3.85),
    5: (16.31, 5.27, 13.36, 1.66, 15.68, 3.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-62.5496, -3.26308e-04, 1.21319e-05, -1.15617e-07, 2.90934e-10),
    2: (-2.98511, 1.55377e-03, -1.45275e-05, 4.52972e-07, 1.66565e-08),
    6: (-0.899768, 1.19555e-03, 1.35242e-05, 4.22012e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.824, 1.0, (1.84954, 40.1)),  # 1
        (4.576, 1.67, None),
        (7.068, 2.0, (1.92286, 18.9)),
        (10.17, d4, None),
        (0.0, -0.3, None),  # 5: stop
        (4.01, 1.7, (1.84954, 40.1)),
        (14.951, 0.5, (1.80809, 22.8)),
        (3.353, 0.68, None),
        (9.515, 1.0, (1.7725, 49.6)),
        (-28.74, 0.1, None),  # 10
        (0.0, d11, None),
        (35.056, 1.3, (1.60311, 60.6)),
        (-26.345, d13, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 15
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
