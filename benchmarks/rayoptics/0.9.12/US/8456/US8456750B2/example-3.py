"""US8456750B2/example-3: zoom lens, 6 elements, 4.066 to 17.5 mm, f/2.79 to 7.08. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.066, 2.79, 39.64, 10.884, 3.652, 1.851),
    2: (8.3, 4.13, 22.04, 4.102, 8.659, 1.753),
    3: (17.5, 7.08, 10.52, 0.677, 19.286, 1.545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.061e-03, -2.0028e-04, 2.7995e-05, -1.3397e-06),
    4: (0.0, -4.5663e-04, -1.3284e-04, 1.6381e-05, -1.0493e-06),
    5: (-0.755, -5.0707e-05, 2.0572e-05, 0.0, 0.0),
    6: (0.0, 6e-04, 0.0, 0.0, 0.0),
    13: (0.0, 2.0363e-04, -3.2867e-05, 1.3298e-06, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-43.2545, 0.7, (1.755, 52.3)),  # 1
        (4.325, 1.25, None),
        (15.0684, 1.75, (1.607, 27)),
        (-27.9154, d4, None),
        (4.0618, 1.55, (1.59201, 67.1)),  # 5
        (-17.7481, 0.0, None),
        (0.0, 0.1, None),  # 7: stop
        (5.5891, 0.8, (1.632, 23)),
        (2.7855, 0.4, None),
        (4.5259, 1.0, (1.60311, 65.4)),  # 10
        (4.5779, d11, None),
        (14.0251, 1.55, (1.59201, 67.1)),
        (-34.1713, d13, None),
        (0.0, 1.0, (1.5168, 63.9)),
        (0.0, 0.71, None),  # 15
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
