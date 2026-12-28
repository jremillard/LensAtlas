"""US8243371B2/table-17: zoom lens, 11 elements, 3.6 to 70.2 mm, f/3.1 to 6. RayOptics 0.9.12.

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
    1: (3.6, 3.1, 42.2, 0.42, 12.201, 2.5, 2.452, 0.505433),
    2: (14.1, 5.0, 11.3, 11.589, 5.435, 8.824, 4.594, 0.497475),
    3: (70.2, 6.0, 2.3, 23.597, 0.946, 13.899, 1.8, 0.498386),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.458e-03, -2.669e-05, -4.796e-06, 0.0),
    12: (0.0, -1.038e-03, -2.952e-05, -3.488e-06, 0.0),
    14: (-1.0, -1.769e-04, 1.788e-04, -2.031e-05, 0.0),
    15: (0.0, 5.39e-04, 1.995e-04, -2.571e-05, 0.0),
    19: (0.0, 5.303e-04, 1.182e-04, -4.444e-06, 0.0),
    20: (0.0, 3.796e-03, -2.177e-04, 8.724e-06, -2.191e-07),
    21: (0.0, 2.715e-03, -2.634e-04, 5.511e-06, 0.0),
    22: (0.0, 1.607e-03, -3.303e-04, 1.924e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.768, 0.78, (2.001, 29.1)),  # 1
        (19.749, 0.513, None),
        (24.301, 1.964, (1.435, 95)),
        (135.63, 0.1, None),
        (19.393, 2.388, (1.59282, 68.6)),  # 5
        (0.0, d6, None),
        (63.645, 0.55, (1.883, 40.8)),
        (6.2, 1.77, None),
        (-17.17, 0.55, (1.7725, 49.6)),
        (6.016, 0.1, None),  # 10
        (5.372, 1.2, (2.00178, 19.3)),
        (13.471, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (4.015, 1.344, (1.497, 81.6)),
        (-10.324, 0.1, None),  # 15
        (3.309, 1.198, (1.48749, 70.4)),
        (6.278, 0.5, (1.90366, 31.3)),
        (2.358, d18, None),
        (25.857, 2.158, (1.54358, 55.7)),
        (-6.398, 0.05, None),  # 20
        (-14.659, 0.55, (1.6355, 23.9)),
        (-409.772, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.64, None),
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
