"""US8243371B2/table-9: zoom lens, 11 elements, 3.6 to 63 mm, f/3.1 to 5.5. RayOptics 0.9.12.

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
    1: (3.6, 3.1, 43.8, 0.42, 12.591, 2.5, 2.737, 0.508233),
    2: (14.1, 4.9, 12.1, 11.159, 5.495, 8.114, 5.126, 0.506985),
    3: (63.0, 5.5, 2.8, 22.091, 1.1, 11.84, 1.8, 0.5016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.381e-03, -1.935e-05, -2.224e-06, 0.0),
    12: (0.0, -1.075e-03, -1.999e-06, -2.218e-06, 0.0),
    14: (-1.0, -1.774e-04, 1.765e-04, -2.021e-05, 0.0),
    15: (0.0, 5.132e-04, 1.991e-04, -2.629e-05, 0.0),
    19: (0.0, 3.729e-04, 7.916e-05, -1.644e-06, 0.0),
    20: (0.0, 3.812e-03, -2.279e-04, 9.876e-06, -1.867e-07),
    21: (0.0, 3.073e-03, -2.291e-04, 5.125e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.51, 0.78, (2.001, 29.1)),  # 1
        (19.466, 0.577, None),
        (23.9, 2.011, (1.4586, 90.2)),
        (150.091, 0.1, None),
        (18.919, 2.438, (1.59282, 68.6)),  # 5
        (0.0, d6, None),
        (115.785, 0.55, (1.883, 40.8)),
        (5.647, 1.735, None),
        (-26.002, 0.55, (1.7725, 49.6)),
        (6.345, 0.1, None),  # 10
        (5.481, 1.2, (2.00178, 19.3)),
        (13.526, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (4.03, 1.349, (1.497, 81.6)),
        (-10.247, 0.1, None),  # 15
        (3.316, 1.23, (1.48749, 70.4)),
        (7.176, 0.5, (1.90366, 31.3)),
        (2.378, d18, None),
        (30.786, 1.803, (1.54358, 55.7)),
        (-6.857, 0.05, None),  # 20
        (-10.965, 0.55, (1.6355, 23.9)),
        (-24.55, d22, None),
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
