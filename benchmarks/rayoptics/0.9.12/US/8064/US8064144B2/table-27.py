"""US8064144B2/table-27: zoom lens, 12 elements, 4.523 to 74.916 mm, f/2.67 to 4.21. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.5227, 2.67412, 40.134, 0.6545, 28.4185, 5.4751, 1.3091, 4.610724),
    2: (32.1468, 3.40666, 6.402, 25.5587, 2.2206, 7.2857, 9.9194, 2.392487),
    3: (74.9158, 4.20747, 2.7184, 32.3597, 1.3091, 20.7204, 0.7504, 4.302079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.89183e-04, -2.49064e-06, 2.77094e-08, 6.84399e-10, -5.15964e-11),
    9: (19.6222, 1.45171e-04, -5.85108e-06, 1.29651e-07, -3.48894e-09, -1.54662e-11),
    16: (0.0, -3.5533e-04, -1.23807e-06, -8.99076e-07, 4.13198e-08, 0.0),
    19: (0.0, -1.5231e-05, 8.65343e-07, -6.40898e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.445, 1.3, (1.84666, 23.8)),  # 1
        (32.725, 6.0, (1.497, 81.6)),
        (-982.643, 0.15, None),
        (31.737, 3.2, (1.60311, 60.7)),
        (80.082, d5, None),  # 5
        (67.965, 0.7, (1.90366, 31.3)),
        (7.582, 4.7, None),
        (-19.909, 0.8, (1.66547, 55.2)),
        (30.643, 0.85, None),
        (20.439, 2.45, (1.92286, 20.9)),  # 10
        (-35.61, 0.6, (1.83481, 42.7)),
        (205.152, d12, None),
        (0.0, 2.3, None),  # 13: stop
        (8.348, 1.9, (1.6968, 55.5)),
        (53.887, 2.25, None),  # 15
        (9.737, 1.58, (1.66547, 55.2)),
        (-19.974, 0.5, (1.71736, 29.5)),
        (6.457, d18, None),
        (13.572, 3.8, (1.60602, 57.4)),
        (-11.077, 0.6, (1.68893, 31.2)),  # 20
        (-48.338, d21, None),
        (0.0, 1.5, (1.51633, 64)),
        (0.0, d23, None),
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
