"""US9432586B2/embodiment-5: zoom lens, 8 elements, 14.489 to 40.534 mm, f/3.64 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (14.4894, 3.64009, 39.9267, 22.6387, 1.7859, 7.848, 14.228572),
    2: (24.2345, 5.2003, None, 8.9507, 4.6434, 12.6784, 14.211902),
    3: (40.5342, 5.82531, None, 0.82, 8.4459, 20.9392, 14.146358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.703282, -9.19536e-06, 6.95522e-07, -7.1125e-09, 2.65621e-11),
    4: (0.0, -4.8715e-05, 5.74271e-07, -9.21956e-09, 2.97866e-11),
    5: (0.0, -8.19097e-06, -1.04169e-06, 2.10158e-08, -6.64784e-10),
    6: (0.0, 3.78892e-05, -1.55547e-06, 3.19629e-08, -8.67234e-10),
    13: (0.0, 2.22548e-04, -1.24649e-05, 5.11837e-07, -9.32953e-09),
    14: (0.0, 2.55244e-04, -1.21377e-05, 4.34042e-07, -7.11501e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (215.3095, 0.8, (1.72916, 54.7)),  # 1
        (11.3245, 4.7044, None),
        (25.6346, 1.9276, (1.6355, 23.9)),
        (53.7232, d4, None),
        (14.1083, 2.9552, (1.80755, 40.9)),  # 5
        (-82.9365, 1.0225, None),
        (0.0, 2.1283, None),  # 7: stop
        (-29.2957, 0.5, (1.8061, 33.3)),
        (9.1465, 3.0542, (1.5168, 64.2)),
        (-14.0378, 1.0, None),  # 10
        (27.8163, 1.5, (1.834, 37.3)),
        (113.1336, d12, None),
        (-82.7393, 1.0, (1.6355, 23.9)),
        (16.0319, d14, None),
        (125.2844, 2.9941, (1.84666, 23.8)),  # 15
        (-42.9846, d16, None),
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
