"""US12663622B2/example-2: zoom lens, 17 elements, 12.48 to 23.088 mm, f/4.14 to 5.51. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (12.4799, 4.14066, 60.8476, 20.3564, 2.7464, 6.7008, 13.0895),
    2: (16.9909, 4.73773, None, 9.666, 2.023, 8.0133, 19.3954),
    3: (23.088, 5.51285, None, 1.5209, 1.4949, 7.3886, 29.9092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.71767e-05, -9.10564e-09, 3.20544e-11, -1.34028e-14, 0.0, 0.0),
    2: (-0.451869, -2.17452e-05, -1.14085e-07, -2.85513e-10, 0.0, 0.0, 0.0),
    3: (0.587632, -8.91572e-05, 9.11132e-08, 2.64445e-09, -2.8691e-11, 1.16339e-13, -1.79352e-16),
    4: (-0.931057, -4.2832e-05, -1.49742e-07, 1.35356e-08, -1.43954e-10, 7.62574e-13, -1.78389e-15),
    18: (0.0, -6.67442e-05, 1.14963e-07, -2.25533e-09, 7.8438e-11, 0.0, 0.0),
    19: (0.0, -5.46366e-06, -8.22762e-08, -2.2946e-09, -3.51939e-11, 7.14245e-13, 0.0),
    29: (0.0, 7.26685e-06, 1.99449e-08, -1.38874e-10, 8.19221e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.9095, 2.0, (1.84855, 47)),  # 1
        (12.4301, 8.4387, None),
        (21.8087, 2.5, (1.59201, 67)),
        (11.0758, 8.6655, None),
        (-64.7241, 1.2, (1.59283, 68.6)),  # 5
        (44.516, 0.4219, None),
        (27.621, 4.7567, (1.66945, 32.4)),
        (-88.1367, d8, None),
        (0.0, 1.4, None),  # 9: stop
        (18.0065, 1.0814, (1.7725, 49.6)),  # 10
        (7.1453, 0.01, (1.56732, 42.8)),
        (7.1453, 6.3, (1.70154, 41.1)),
        (-20.5474, 0.6611, None),
        (-16.386, 0.6, (2.001, 29.1)),
        (16.519, 0.01, (1.56732, 42.8)),  # 15
        (16.519, 3.4323, (1.497, 81.6)),
        (-90.1997, 0.2, None),
        (40.5083, 5.4138, (1.55332, 71.7)),
        (-13.3869, 0.2, None),
        (252.585, 1.97, (1.80827, 21.6)),  # 20
        (-55.6621, d21, None),
        (74.0387, 3.8423, (1.94595, 18)),
        (-29.3027, 0.01, (1.56732, 42.8)),
        (-29.3027, 0.6, (1.92119, 24)),
        (21.5255, d25, None),  # 25
        (-65.03, 8.1525, (1.497, 81.6)),
        (-13.5631, 0.2, None),
        (-13.6035, 1.2, (1.80255, 28.2)),
        (-28.586, d29, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
