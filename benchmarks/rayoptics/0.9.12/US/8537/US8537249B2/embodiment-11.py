"""US8537249B2/embodiment-11: zoom lens, 14 elements, 46.35 to 169.751 mm, f/4.12 to 5.77.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3497, 4.12039, 13.2846, 1.314, 26.9275, 2.8399, 22.5378, 2.0899, 15.049679),
    2: (88.7127, 4.94435, 6.8431, 15.0273, 13.2142, 6.5131, 15.8042, 5.1503, 15.04921),
    3: (169.7506, 5.7688, 3.5702, 27.2023, 1.0393, 2.6, 16.1489, 8.7188, 15.047798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.65606e-05, 2.96094e-09, -5.51539e-10, -1.23508e-11),
    12: (0.0, 3.95684e-06, 1.17275e-07, -3.1082e-09, 3.06075e-12),
    17: (0.0, -2.21444e-05, 1.3606e-07, -4.73887e-09, 4.21207e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.224, 4.1625, (1.48749, 70.4)),  # 1
        (-320.5703, 0.15, None),
        (36.8024, 1.0, (1.85026, 32.3)),
        (24.5963, 5.0, (1.497, 81.6)),
        (113.6485, d5, None),  # 5
        (204.9789, 0.8, (1.8061, 33.3)),
        (13.0819, 2.5308, (1.94595, 18)),
        (24.3672, 1.8068, None),
        (-39.5675, 0.7, (1.8042, 46.5)),
        (91.0487, d10, None),  # 10
        (17.8147, 4.8376, (1.73077, 40.5)),
        (-238.6934, 1.5735, None),
        (0.0, 1.5, None),  # 13: stop
        (53.3719, 0.8, (1.90366, 31.3)),
        (12.3654, 3.6759, (1.48749, 70.4)),  # 15
        (39.6483, 1.6, None),
        (21.9977, 4.876, (1.58913, 61.3)),
        (-21.4614, 0.7, (1.76182, 26.6)),
        (-34.4576, d19, None),
        (38.4534, 0.7, (1.7725, 49.6)),  # 20
        (15.2648, d21, None),
        (-24.2069, 0.8, (1.8042, 46.5)),
        (137.2031, d23, None),
        (54.8189, 4.0266, (1.84666, 23.8)),
        (-50.7394, d25, None),  # 25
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
