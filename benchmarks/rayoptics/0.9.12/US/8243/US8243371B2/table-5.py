"""US8243371B2/table-5: zoom lens, 11 elements, 4.4 to 63.85 mm, f/3.4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (4.4, 3.4, 45.0, 0.5, 18.141, 6.897, 2.0, 0.590817),
    2: (20.0, 4.7, 10.4, 17.457, 5.316, 10.04, 7.08, 0.591748),
    3: (63.85, 6.0, 3.2, 27.459, 1.4, 19.125, 2.6, 0.592454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -9.062e-05, -1.928e-05, 3.931e-07, 0.0),
    12: (0.0, -2.131e-04, -1.764e-05, 2.624e-07, 0.0),
    14: (-1.0, -7.1e-05, 3.833e-05, 6.951e-07, 0.0),
    15: (0.0, 1.852e-04, 5.591e-05, -8.447e-07, 0.0),
    19: (0.0, -2.234e-04, 1.335e-05, -3e-06, 0.0),
    20: (0.0, 2.386e-03, -2.275e-04, 4.424e-06, 6.688e-09),
    21: (0.0, 2.303e-03, -2.053e-04, 6.248e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.353, 0.9, (2.001, 29.1)),  # 1
        (28.082, 0.489, None),
        (32.49, 2.706, (1.4586, 90.2)),
        (1227.295, 0.1, None),
        (26.299, 2.897, (1.59282, 68.6)),  # 5
        (1000.0, d6, None),
        (-1000.0, 0.7, (1.883, 40.8)),
        (5.657, 2.524, None),
        (-84.832, 0.7, (1.7725, 49.6)),
        (13.108, 0.1, None),  # 10
        (10.789, 1.4, (2.00178, 19.3)),
        (53.499, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (5.451, 1.45, (1.497, 81.6)),
        (-13.861, 0.1, None),  # 15
        (4.64, 1.2, (1.48749, 70.4)),
        (9.555, 0.7, (1.90366, 31.3)),
        (3.586, d18, None),
        (13.0, 2.1, (1.54358, 55.7)),
        (-13.279, 0.15, None),  # 20
        (-13.465, 0.7, (1.6355, 23.9)),
        (-71.694, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
