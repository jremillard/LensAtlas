"""US8004772B2/table-144: zoom lens, 7 elements, 4.839 to 24.708 mm, f/2.88 to 6.65. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.8387, 2.88073, 38.8209, 11.44, 0.9838, 4.6478, 1.063253),
    2: (10.409, 4.54052, None, 3.4674, 6.4142, 5.4791, 1.069531),
    3: (24.7076, 6.64735, None, 0.15, 25.129, 1.7725, 0.974792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.22213e-04, -5.8078e-06, 5.15896e-08, 0.0),
    2: (-1.5152, 1.64681e-03, 1.57014e-05, -4.00394e-07, 1.75249e-08),
    5: (-0.440198, 1.03406e-06, 1.84751e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.988, 1.35, (1.883, 40.8)),  # 1
        (4.844, 1.425, None),
        (6.476, 1.6, (1.92287, 18.9)),
        (9.526, d4, None),
        (4.208, 2.0, (1.78129, 58)),  # 5
        (9.08, 0.5, (1.64147, 23.9)),
        (3.673, 0.48, None),
        (8.429, 0.5, (1.75881, 27.4)),
        (4.046, 2.0, (1.60469, 40.7)),
        (-12.41, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (110.981, 1.6, (1.60311, 60.6)),
        (-22.556, d13, None),
        (0.0, 1.4, (1.51633, 64.1)),
        (0.0, d15, None),  # 15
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
