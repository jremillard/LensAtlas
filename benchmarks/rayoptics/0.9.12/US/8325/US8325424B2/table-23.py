"""US8325424B2/table-23: zoom lens, 8 elements, 5.143 to 29.042 mm, f/3.17 to 5.56. RayOptics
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
    1: (5.1434, 3.16726, 39.9424, 0.5, 15.7039, 3.8122, 4.4189, 0.494344),
    2: (12.2384, 3.84698, None, 9.9099, 5.4929, 6.0562, 5.8852, 0.507741),
    3: (29.0417, 5.55779, None, 17.8974, 1.45, 16.2028, 2.7792, 0.49953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.07024e-04, -1.68199e-06, 1.05423e-08, 0.0),
    5: (-2.21584, 1.55616e-03, -1.26061e-05, 2.01423e-07, -1.53348e-09),
    9: (-0.425982, -7.34038e-06, 2.29644e-05, -6.67959e-06, 7.69046e-07),
    14: (0.0, 5.76025e-05, 1.05741e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.24654, 0.8, (1.92286, 20.9)),  # 1
        (19.47359, 2.9, (1.7725, 49.6)),
        (109.6885, d3, None),
        (-124.5321, 0.95, (1.85976, 40.6)),
        (5.25923, 1.7565, None),  # 5
        (8.20781, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.65332, 2.45, (1.80139, 45.4)),
        (14.95742, 0.5, (1.92286, 20.9)),  # 10
        (4.24062, 0.48, None),
        (13.11167, 1.5, (1.8042, 46.5)),
        (-19.3414, d13, None),
        (18.34229, 1.7, (1.8208, 42.7)),
        (-317.8859, d15, None),  # 15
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
