"""US8325425B2/table-61: zoom lens, 8 elements, 6.457 to 42.241 mm, f/3.43 to 5.93. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.4574, 3.43301, 33.6879, 0.5, 16.7547, 3.9231, 5.9032, 0.494507),
    2: (16.4623, 3.85, None, 11.6929, 5.2707, 3.9579, 8.0996, 0.541755),
    3: (42.2414, 5.93349, None, 18.6778, 1.45, 18.3061, 2.6465, 0.506042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.83404e-05, 5.29405e-08, 1.02032e-09, 0.0),
    5: (-3.21567, 1.68391e-03, -3.0605e-05, 7.28861e-07, -5.38787e-09),
    9: (-0.345514, -2.0795e-05, 2.45075e-05, -6.29992e-06, 6.15382e-07),
    14: (0.0, 5.07793e-05, 3.47763e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.63915, 0.8, (1.92286, 20.9)),  # 1
        (17.69162, 2.9, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.96172, 1.3966, None),  # 5
        (8.2621, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.65521, 2.5009, (1.80139, 45.4)),
        (11.21394, 0.5, (1.92286, 20.9)),  # 10
        (4.06867, 0.5, None),
        (11.22865, 1.5, (1.8042, 46.5)),
        (-68.81526, d13, None),
        (15.96294, 1.7, (1.8061, 40.7)),
        (-270.0127, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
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
