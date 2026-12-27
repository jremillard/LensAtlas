"""US7593165B2/example-2: zoom lens, 11 elements, 5.045 to 58.728 mm, f/2.85 to 3.72. RayOptics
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
    1: (5.045, 2.85, 38.672, 0.5, 23.7817, 1.9247, 3.0716, 1.199632),
    2: (17.457, 3.66, None, 13.501, 9.0898, 4.5351, 5.5886, 1.199753),
    3: (58.728, 3.723, None, 25.2626, 2.114, 4.1011, 6.5018, 1.19853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.2969e-04, -3.0803e-06, 2.957e-07, -1.0851e-08),
    18: (0.0, -3.5251e-04, 3.6953e-05, -2.7487e-06, 1.0236e-07),
    19: (0.0, -1.8125e-04, 9.0172e-05, -8.9051e-06, 3.3805e-07),
    20: (0.0, 6.9924e-04, 3.5395e-05, -1.2193e-06, 2.5073e-08),
    21: (0.0, 6.1531e-04, 4.6297e-05, -1.8354e-06, 5.167e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.395, 1.5, (1.84666, 23.78)),  # 1
        (26.56, 4.9, (1.48749, 70.45)),
        (523.361, 0.1, None),
        (26.474, 3.3, (1.8042, 46.49)),
        (84.037, d5, None),  # 5
        (44.137, 0.9, (1.883, 40.8)),
        (8.745, 4.3, None),
        (-18.437, 0.7, (1.713, 53.93)),
        (12.11, 1.4, None),
        (15.082, 2.0, (1.92286, 20.88)),  # 10
        (62.42, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (16.978, 1.7, (1.8061, 40.71)),
        (-42.885, 2.3, None),
        (24.047, 2.0, (1.84666, 23.78)),  # 15
        (7.899, 3.2, (1.51823, 58.96)),
        (-11.468, d17, None),
        (45.212, 2.6, (1.607, 27.1)),
        (6.247, d19, None),
        (29.985, 3.6, (1.53048, 55.72)),  # 20
        (-10.329, 3.121, None),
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
