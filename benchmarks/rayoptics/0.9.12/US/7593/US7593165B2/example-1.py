"""US7593165B2/example-1: zoom lens, 11 elements, 5.045 to 58.729 mm, f/2.85 to 3.71. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d19, d23
    1: (5.045, 2.85, 38.671, 0.5, 22.9742, 1.8999, 3.2241, 1.201119),
    2: (17.457, 3.675, None, 13.325, 8.4067, 4.8632, 5.6089, 1.200969),
    3: (58.729, 3.71, None, 25.5846, 2.0879, 3.8758, 6.9544, 1.19975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.2187e-04, -2.8444e-06, 3.0018e-07, -1.2141e-08),
    18: (0.0, -4.9561e-04, 4.569e-05, -3.7376e-06, 1.354e-07),
    19: (0.0, -5.1491e-04, 1.1034e-04, -1.1945e-05, 4.49e-07),
    20: (0.0, 7.4489e-04, 4.3708e-05, -1.547e-06, 3.0185e-08),
    21: (0.0, 6.3073e-04, 4.5911e-05, -1.5436e-06, 4.7787e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.749, 1.5, (1.84666, 23.78)),  # 1
        (26.496, 4.76, (1.48749, 70.45)),
        (452.582, 0.1, None),
        (26.644, 3.3, (1.8042, 46.49)),
        (83.835, d5, None),  # 5
        (36.603, 0.9, (1.883, 40.8)),
        (8.6, 4.3, None),
        (-16.472, 0.7, (1.72916, 54.66)),
        (12.459, 1.3, None),
        (15.204, 2.0, (1.92286, 20.88)),  # 10
        (77.446, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (17.629, 1.6, (1.8061, 40.71)),
        (-60.832, 2.3, None),
        (20.004, 2.0, (1.84666, 23.78)),  # 15
        (7.873, 3.1, (1.5168, 64.2)),
        (-11.795, d17, None),
        (20.184, 2.3, (1.607, 27.1)),
        (5.706, d19, None),
        (32.453, 3.5, (1.53048, 55.72)),  # 20
        (-11.189, 3.437, None),
        (0.0, 1.1, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
