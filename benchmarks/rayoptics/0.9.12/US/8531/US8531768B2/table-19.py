"""US8531768B2/table-19: zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 3.6, 46.0, 24.001, 4.388, 10.202, 3.179734),
    2: (29.74, 5.2, 25.4, 9.96, 22.117, 6.266, 3.17758),
    3: (53.51, 5.8, 14.9, 2.082, 46.545, 1.0, 3.172124),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.252e-04, 4.141e-07, -1.069e-09),
    4: (0.0, -1.457e-04, 4.617e-07, -1.26e-09),
    8: (-1.456, 2.128e-05, 7.923e-08, 0.0),
    9: (0.0, 6.995e-05, -1.187e-07, 0.0),
    17: (0.0, 1.646e-06, -5.232e-08, 4.156e-11),
    18: (0.0, 2.021e-05, -8.821e-08, 8.4e-11),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (232.866, 1.2, (1.8042, 46.5)),  # 1
        (15.783, 5.522, None),
        (55.984, 1.4, (1.54358, 55.7)),
        (31.854, 0.109, None),
        (37.066, 2.557, (1.84666, 23.8)),  # 5
        (241.925, d6, None),
        (0.0, 0.2, None),  # 7: stop
        (14.361, 3.458, (1.6935, 53.2)),
        (-31.575, 0.1, None),
        (28.472, 2.793, (1.48749, 70.4)),  # 10
        (-42.946, 2.0, (1.69895, 30)),
        (11.207, 2.353, None),
        (-55.437, 1.614, (1.6968, 55.5)),
        (-15.296, 1.164, None),
        (-263.247, 0.8, (1.72916, 54.7)),  # 15
        (23.246, d16, None),
        (-283.576, 4.922, (1.54358, 55.7)),
        (-28.643, d18, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
