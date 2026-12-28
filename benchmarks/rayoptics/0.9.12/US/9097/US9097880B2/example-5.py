"""US9097880B2/example-5: zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d7, d14, d18, d22
    1: (18.2, 3.61, 36.77, 23.01, 2.25, 10.36, 7.83, 0.504243),
    2: (35.22, 5.31, 21.11, 7.71, 0.85, 9.43, 19.32, 0.488713),
    3: (52.1, 7.0, 14.63, 3.28, -0.56, 8.98, 30.33, 0.481273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.50689e-06, 4.97218e-08, -4.36623e-10, 1.27517e-12),
    8: (0.0, 3.85936e-05, 2.90621e-07, 1.75936e-08, 0.0),
    14: (0.0, 3.14991e-04, 2.32339e-06, 1.57121e-07, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (209.292, 0.7, (1.883, 40.8)),  # 1
        (15.755, 0.27, None),
        (15.9, 1.74, (1.5311, 56)),
        (15.473, 2.93, None),
        (17.356, 2.6, (1.92286, 20.9)),  # 5
        (26.517, d6, None),
        (0.0, d7, None),  # 7: stop
        (10.078, 3.0, (1.6935, 53.2)),
        (41.379, 0.49, None),
        (19.773, 2.6, (1.55332, 71.7)),  # 10
        (-20.609, 0.7, (1.76182, 26.5)),
        (31.011, 0.64, None),
        (-96.706, 0.9, (1.76802, 49.2)),
        (1103.906, d14, None),
        (901.149, 2.1, (1.80518, 25.4)),  # 15
        (-36.521, 2.36, None),
        (-14.4, 0.9, (1.804, 46.6)),
        (-38.55, d18, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
