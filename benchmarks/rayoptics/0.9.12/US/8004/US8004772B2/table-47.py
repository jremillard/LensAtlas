"""US8004772B2/table-47: zoom lens, 7 elements, 4.823 to 23.869 mm, f/2.93 to 6.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (4.823, 2.92673, 41.2896, 15.5588, 2.636, 3.2715, 0.429663),
    2: (9.8989, 4.29935, None, 5.1363, 6.7258, 3.9858, 0.358665),
    3: (23.8686, 6.02423, None, 0.2, 20.8516, 2.6861, 0.388056),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.40989, 8.22545e-04, 7.45234e-06, -3.31504e-06, 2.82561e-07, -9.82067e-09, 1.18701e-10),
    3: (0.0, 1.68883e-04, 3.36e-06, -2.18923e-06, 1.71073e-07, -5.50897e-09, 6.19721e-11),
    5: (0.0, -9.17209e-04, -1.14922e-05, -3.86295e-07, -1.69119e-07, 3.29873e-08, -1.52387e-09),
    12: (0.0, 3.44434e-05, 2.52919e-05, -1.15251e-06, 1.31557e-07, -3.96388e-09, 0.0),
    13: (0.0, 5.44445e-04, -1.16407e-05, 1.60284e-06, 3.3308e-08, -2.54996e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.99756, 1.06, (1.8528, 39)),  # 1
        (5.92693, 1.504, None),
        (8.66891, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.04238, 1.473, (1.68863, 52.8)),  # 5
        (-31.84957, 0.1, None),
        (7.97831, 1.5226, (1.83481, 42.7)),
        (-7.42943, 0.01, (1.56732, 42.8)),
        (-7.42943, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-124.5368, 1.334, (1.68863, 52.8)),
        (-11.63546, d13, None),
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d17, None),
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
