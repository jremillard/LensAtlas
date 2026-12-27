"""US8031410B2/example-3: zoom lens, 7 elements, 5 to 21.73 mm, f/2.8 to 6. RayOptics 0.9.12.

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
    1: (5.0, 2.8, 42.325, 16.08, 7.07, 0.1),
    2: (11.5, 4.05, None, 4.39, 7.55, 4.45),
    3: (21.73, 6.0, None, 0.1, 8.25, 11.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.20058e-04, 3.10909e-05, -7.92171e-07, 6.10314e-09),
    2: (0.0, -1.12448e-03, 3.27663e-05, 8.21328e-07, -5.94616e-08),
    3: (0.0, -8.0054e-04, 6.76366e-07, 0.0, 0.0),
    4: (0.0, -7.01577e-04, -3.25633e-06, 0.0, 0.0),
    6: (-0.352, -3.72388e-04, 3.72034e-06, -2.32283e-07, 0.0),
    12: (-0.313, -4.13323e-04, -2.24764e-05, -1.05345e-07, -1.09212e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.874, 1.9, None),
        (14.795, 1.73, (2.1022, 16.8)),
        (40.47, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.566, 2.4, (1.51633, 64.14)),
        (22.306, 0.5, (1.90366, 31.32)),
        (5.05, 2.15, (1.60738, 56.81)),
        (-23.492, 0.1, None),
        (15.155, 1.57, (1.497, 81.54)),  # 10
        (-32.396, d11, None),
        (-3.4, 1.0, (1.497, 81.54)),
        (-5.534, d13, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
