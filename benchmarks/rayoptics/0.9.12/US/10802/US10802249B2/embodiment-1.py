"""US10802249B2/embodiment-1: zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.71, 4.12, 41.2, 0.7, 23.13, 2.33, 3.65, 1.99, 11.67, 11.49),
    2: (39.34, 4.12, 28.81, 11.1, 10.84, 3.41, 2.57, 2.08, 11.58, 21.44),
    3: (67.99, 4.12, 17.65, 24.09, 2.0, 4.99, 0.99, 1.2, 12.47, 39.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.39681e-05, -9.946e-09, -4.32812e-10, 2.18825e-12),
    11: (0.0, 4.258e-05, -1.32388e-07, 4.29502e-10, 2.79238e-13),
    15: (0.0, 2.56431e-05, 1.30909e-07, -1.51007e-09, 7.72682e-12),
    22: (0.0, -8.00112e-06, -7.13984e-09, 2.00109e-11, -2.96168e-13),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.366, 4.85, (1.72916, 54.7)),  # 1
        (264.531, d2, None),
        (81.694, 1.4, (1.90043, 37.4)),
        (16.034, 8.92, None),
        (-102.984, 1.0, (1.59522, 67.7)),  # 5
        (37.985, 0.5, None),
        (31.566, 3.89, (2.00069, 25.5)),
        (136.147, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (16.022, 6.42, (1.58313, 59.5)),  # 10
        (-32.008, 0.81, None),
        (-64.027, 0.8, (1.53172, 48.8)),
        (14.474, d13, None),
        (23.234, 4.16, (1.4971, 81.6)),
        (-31.33, d15, None),  # 15
        (-70.257, 4.36, (1.6935, 53.2)),
        (-12.679, 1.0, (2.00069, 25.5)),
        (-20.377, d18, None),
        (59.904, 0.8, (1.95375, 32.3)),
        (18.402, d20, None),  # 20
        (-19.606, 1.6, (1.58313, 59.4)),
        (-60.776, 0.15, None),
        (-838.394, 5.02, (1.92286, 20.9)),
        (-41.738, d24, None),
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
