"""US8711489B2/example-1-4: zoom lens, 10 elements, 12.241 to 48.979 mm, f/3.57 to 6.43. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d16, d18
    1: (12.241, 3.57, 45.0, 5.7, 30.2393, 2.0, 11.1446),
    2: (24.485, 5.91, None, 6.5, 13.6393, 4.5383, 24.4063),
    3: (48.979, 6.43, None, 5.2883, 1.3, 14.8313, 27.6642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-679.7185, 6.7199e-05, -3.9402e-07, 5.5522e-10, 4.5495e-12, -1.5151e-14),
    4: (-4.9637, 1.4532e-04, -7.1863e-07, -1.1122e-09, 2.7613e-11, -8.858e-14),
    9: (0.0, -6.9472e-06, 8.8043e-08, -3.7014e-09, 2.881e-11, 0.0),
    15: (1.6031, -2.476e-04, -8.2791e-07, -1.4252e-07, 5.7952e-09, -1.0305e-10),
    16: (-3.625, -5.7091e-05, 5.7708e-07, -9.7804e-08, 4.4932e-09, -7.3015e-11),
    17: (766.4831, 1.0404e-04, -1.1629e-05, 8.0316e-07, -2.5502e-08, 2.6928e-10),
    18: (4.255, 3.8276e-05, -1.4085e-05, 8.4925e-07, -2.6804e-08, 2.7703e-10),
}  # fmt: skip


def rows(d6, d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.6738, 1.6, (1.804, 46.57)),  # 1
        (16.0249, 6.69, None),
        (150.0, 1.5, (1.58313, 59.38)),
        (16.4876, 4.2, None),
        (27.0347, 3.5, (1.84666, 23.78)),  # 5
        (0.0, d6, None),
        (-28.3216, 0.8, (1.7725, 49.6)),
        (-200.0, d8, None),
        (15.7232, 3.0, (1.744, 44.78)),
        (-490.3068, 1.5, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (16.336, 3.82, (1.497, 81.54)),
        (-23.2523, 0.8, (1.91082, 35.25)),
        (12.1999, 0.49, None),
        (12.0007, 3.15, (1.497, 81.54)),  # 15
        (-17.4719, d16, None),
        (-444.8035, 0.8, (1.6935, 53.21)),
        (17.5046, d18, None),
        (-145.7109, 2.25, (1.92286, 18.9)),
        (-36.6904, 10.5, None),  # 20
        (0.0, 4.08, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
