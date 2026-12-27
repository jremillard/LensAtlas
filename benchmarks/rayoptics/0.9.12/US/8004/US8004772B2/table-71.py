"""US8004772B2/table-71: zoom lens, 7 elements, 4.846 to 26.963 mm, f/2.9 to 7.34. RayOptics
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
    1: (4.846, 2.90201, 39.6112, 11.44, 0.5529, 5.1398, 1.049224),
    2: (10.4141, 4.44683, None, 2.8111, 2.7579, 8.3769, 1.082204),
    3: (26.9631, 7.33626, None, 0.15, 28.0785, 0.296, 0.983436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.5359e-04, -5.06029e-06, 7.20897e-08, 0.0),
    2: (-1.59957, 1.57219e-03, 1.11451e-05, -8.91772e-07, 5.36076e-08),
    5: (-0.43378, 2.7311e-06, 5.63913e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.533, 1.35, (1.883, 40.8)),  # 1
        (4.961, 1.472, None),
        (6.673, 1.6, (1.92287, 18.9)),
        (10.192, d4, None),
        (4.208, 2.0, (1.78129, 58)),  # 5
        (9.608, 0.5, (1.64147, 23.9)),
        (3.585, 0.48, None),
        (7.931, 0.5, (1.75881, 27.4)),
        (4.136, 2.0, (1.60469, 40.7)),
        (-14.129, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-154.557, 1.6, (1.60311, 60.6)),
        (-16.645, d13, None),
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
