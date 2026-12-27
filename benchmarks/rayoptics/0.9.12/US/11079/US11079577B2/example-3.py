"""US11079577B2/example-3: zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d17, d20, d22, d26
    1: (22.7, 2.92, 45.13, 59.091, 13.328, 2.5, 9.032, 12.353, 2.147, 16.687769),
    2: (50.0, 2.92, None, 10.83, 1.0, 14.191, 7.248, 19.355, 3.969, 28.180537),
    3: (67.9, 2.92, None, 2.0, 1.0, 22.877, 2.0, 19.924, 2.006, 36.331681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 2.64488e-06, 7.93387e-10, -2.18796e-13, 2.18394e-15, -6.349e-19),
    3: (0.0, -2.63676e-07, -4.45738e-10, 9.6101e-13, -3.72624e-16, 0.0),
    23: (0.0, -2.62769e-07, 7.24281e-10, -9.63646e-13, -6.01683e-15, 0.0),
    26: (0.0, 5.86678e-07, 1.11104e-09, 1.08716e-11, -2.0506e-14, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d17, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 2.9, (1.74389, 49.53)),  # 1
        (29.9416, 15.494, None),
        (-200.8674, 2.1, (1.69343, 53.3)),
        (44.6733, 7.746, (1.85, 27.03)),
        (318.4789, d5, None),  # 5
        (108.1956, 5.825, (1.804, 46.6)),
        (-62.4397, 1.5, (1.84666, 23.8)),
        (-135.1571, d8, None),
        (39.6194, 1.5, (1.84666, 23.8)),
        (27.1969, 9.538, (1.603, 65.44)),  # 10
        (-223.7185, d11, None),
        (0.0, 2.115, None),  # 12: stop
        (-77.7324, 1.3, (1.83481, 42.73)),
        (186.4173, 1.924, None),
        (-51.8167, 1.3, (1.801, 34.92)),  # 15
        (27.463, 5.44, (1.80809, 22.74)),
        (-78.0293, d17, None),
        (273.2433, 1.5, (1.95, 29.37)),
        (29.671, 6.516, (1.59319, 67.9)),
        (-41.4738, d20, None),  # 20
        (39.0977, 6.5, (1.48749, 70.31)),
        (-208.2456, d22, None),
        (-736.4795, 8.5, (1.55332, 71.67)),
        (-42.9142, 6.153, None),
        (-34.6367, 1.5, (1.67798, 54.89)),  # 25
        (147.0962, d26, None),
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
