"""US8169714B2/example-2: zoom lens, 11 elements, 9.18 to 17.64 mm, f/4.08 to 5.77. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d21
    1: (9.18, 4.08, 52.95, 23.825, 14.981),
    2: (17.64, 5.77, 32.05, 1.526, 28.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (224.787, 5.577e-05, -2.794e-07, 6.255e-10, -6.712e-13, 0.0),
    2: (-0.319, 1.256e-05, 2.775e-07, -5.365e-09, -1.023e-11, 8.892e-14),
    20: (1.671, -9.687e-06, 6.555e-07, -5.731e-10, 4.395e-12, 0.0),
    21: (-4.8048, 4.627e-05, 3.683e-07, 3.16e-09, 3.753e-12, 0.0),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (259.881, 2.862, (1.8061, 40.92)),  # 1
        (12.09, 6.66, None),
        (-129.165, 1.514, (1.72, 46.02)),
        (16.241, 3.975, None),
        (26.845, 4.244, (1.7552, 27.51)),  # 5
        (-84.436, d6, None),
        (200.319, 1.488, (1.72, 43.69)),
        (-52.917, 3.145, None),
        (0.0, 1.019, None),  # 9: stop
        (11.325, 1.699, (1.717, 47.92)),  # 10
        (16.811, 2.012, None),
        (15.96, 3.119, (1.497, 81.54)),
        (-24.642, 0.215, None),
        (-27.181, 2.085, (1.883, 40.76)),
        (8.486, 4.355, (1.4875, 70.23)),  # 15
        (485.707, 0.2, None),
        (16.881, 7.652, (1.4875, 70.23)),
        (-10.733, 1.0, (1.8061, 40.92)),
        (289.247, 2.011, None),
        (35.05, 5.388, (1.7432, 49.34)),  # 20
        (-42.199, d21, None),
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
