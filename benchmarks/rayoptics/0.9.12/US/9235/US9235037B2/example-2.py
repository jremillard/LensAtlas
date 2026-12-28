"""US9235037B2/example-2: zoom lens, 9 elements, 12.238 to 39.198 mm, f/3.62 to 5.74. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (12.238, 3.623, 45.7, 21.371, 2.963, 6.523),
    2: (21.897, 4.468, 26.6, 8.88, 7.372, 10.138),
    3: (39.198, 5.736, 15.4, 1.55, 14.846, 14.711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.8576e-04, 1.7552e-05, -3.6978e-07, 4.0188e-09, -1.791e-11),
    4: (0.0, -5.5517e-04, 1.8119e-05, -3.9773e-07, 4.4257e-09, -2.0135e-11),
    8: (0.0, -5.5324e-05, -1.0806e-06, 6.2866e-08, -1.3181e-09, 0.0),
    9: (0.0, 8.0278e-05, -9.0607e-07, 5.3088e-08, -1.2194e-09, 0.0),
    14: (0.0, -4.5593e-05, 7.2127e-07, -3.1059e-08, 7.7622e-10, 0.0),
    15: (0.0, 1.3073e-03, -5.9677e-05, 1.742e-06, -2.2403e-08, 0.0),
    16: (0.0, 1.3701e-03, -5.5301e-05, 1.5193e-06, -1.8679e-08, 0.0),
    17: (0.0, 2.3484e-05, -3.0325e-08, 4.1172e-09, -3.9432e-11, 1.272e-13),
    18: (0.0, 2.7567e-05, -9.5799e-08, 3.163e-09, -2.4649e-11, 7.79e-14),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.137, 0.8, (1.883, 40.76)),  # 1
        (10.297, 4.648, None),
        (-598.623, 0.7, (1.497, 81.54)),
        (18.149, 0.2, None),
        (20.632, 2.125, (1.84666, 23.78)),  # 5
        (77.931, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (12.153, 2.368, (1.6935, 53.18)),
        (-53.853, 1.749, None),
        (16.081, 0.7, (2.001, 29.13)),  # 10
        (11.478, 1.177, None),
        (23.763, 0.4, (1.90366, 31.32)),
        (9.5, 3.221, (1.497, 81.54)),
        (-17.393, d14, None),
        (-24.713, 0.6, (1.53071, 55.69)),  # 15
        (21.274, d16, None),
        (-251.001, 3.3, (1.76802, 49.24)),
        (-24.035, 13.974, None),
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
