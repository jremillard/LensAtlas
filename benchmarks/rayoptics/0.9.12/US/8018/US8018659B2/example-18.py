"""US8018659B2/example-18: zoom lens, 12 elements, 6.046 to 29.957 mm, f/3.93 to 4.87. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20
    1: (6.04558, 3.9288, 36.8, 0.60348, 9.44247, 5.11648, 4.13795),
    2: (13.53353, 4.2737, 16.0, 5.37422, 4.67824, 3.19734, 6.06764),
    3: (29.95661, 4.8656, 7.2, 8.6685, 1.3775, 1.25573, 7.99887),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0291, -4.4047e-05, 1.3091e-07, -1.1089e-08),
    6: (0.1497, -1.2063e-04, -2.7557e-06, 0.0),
    7: (0.0325, 2.2798e-05, -3.3627e-07, 0.0),
    16: (0.1348, -1.899e-04, -6.2525e-06, 3.0401e-07),
    18: (-0.1035, -3.0165e-04, 4.9551e-06, -2.7005e-07),
    23: (-0.1697, 1.742e-05, -6.7687e-06, 7.076e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.6145, 1.0, (2.00069, 25.46)),  # 1
        (13.0239, 2.1, None),
        (0.0, 9.5, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (13.1656, 0.1, (1.63494, 23.22)),  # 5
        (9.525, 2.8, (1.7432, 49.34)),
        (-32.7902, d7, None),
        (-32.8022, 0.5, (1.804, 46.57)),
        (11.6063, 0.6, None),
        (-31.9837, 0.5, (1.7725, 49.6)),  # 10
        (4.9153, 1.0, (1.8081, 22.76)),
        (18.158, 0.4, None),
        (-25.1963, 0.5, (1.788, 47.37)),
        (36.1464, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (12.513, 1.5, (1.51633, 64.14)),
        (-43.0156, d17, None),
        (15.0982, 2.2, (1.7432, 49.34)),
        (-6.5686, 0.5, (1.8081, 22.76)),
        (-12.4845, d20, None),  # 20
        (-60.8709, 0.6, (2.095, 29.4)),
        (10.3767, 7.3472, None),
        (7.4713, 2.3, (1.5254, 56.25)),
        (40.1581, 2.66593, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 25
        (0.0, 0.8001, None),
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
