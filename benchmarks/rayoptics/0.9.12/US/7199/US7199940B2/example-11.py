"""US7199940B2/example-11: zoom lens, 16 elements, 5.82 to 44.23 mm, f/2.49 to 3.77. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d31
    1: (5.82, 2.49, 32.34, 1.6, 20.5326, 6.5, 4.0651, 1.330036),
    2: (16.0, 2.99, 12.515, 11.1393, 9.0517, 2.2817, 12.5666, 1.329954),
    3: (30.0, 3.17, 6.725, 17.4393, 5.9063, 2.0773, 15.0321, 1.32972),
    4: (44.23, 3.77, 4.55, 18.0958, 2.5118, 1.7158, 22.5666, 1.329202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 1.4314e-04, -2.1112e-07, -1.6666e-08, 2.8708e-10),
    21: (1.2791, -7.607e-05, -2.6563e-07, 2.257e-08, -3.3764e-10),
}  # fmt: skip


def rows(d5, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.6044, 1.3, (1.84666, 23.78)),  # 1
        (23.0, 5.3, (1.713, 53.85)),
        (100.9202, 0.1, None),
        (23.4629, 3.65, (1.49782, 82.52)),
        (59.8785, d5, None),  # 5
        (88.5329, 0.13, (1.55389, 38.09)),
        (39.6571, 1.1, (1.83481, 42.72)),
        (7.5344, 3.45, None),
        (-15.0929, 2.25, (1.717, 47.93)),
        (9.9592, 2.8, (1.84666, 23.78)),  # 10
        (-28.7399, 0.95, None),
        (-8.4622, 1.2, (1.713, 53.85)),
        (-17.6123, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (15.0669, 0.9, (1.8061, 40.94)),  # 15
        (9.1457, 3.2, (1.49782, 82.52)),
        (-49.8115, 0.55, None),
        (18.791, 2.0, (1.48749, 70.24)),
        (-43.4181, 0.9, (1.56384, 60.69)),
        (50.0, d20, None),  # 20
        (19.7825, 2.5, (1.58913, 61.24)),
        (-49.13, 1.7, None),
        (86.3436, 1.2, (1.834, 37.17)),
        (9.7, 3.3, (1.48749, 70.24)),
        (-31.5477, d25, None),  # 25
        (22.7664, 1.6, (1.48749, 70.24)),
        (100.0, 2.7701, None),
        (0.0, 2.7, (1.5168, 64.2)),
        (0.0, 1.0, None),
        (0.0, 0.8, (1.54437, 70.51)),  # 30
        (0.0, d31, None),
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
