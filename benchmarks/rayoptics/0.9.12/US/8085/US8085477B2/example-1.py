"""US8085477B2/example-1: zoom lens, 7 elements, 3.215 to 8.497 mm, f/2.8 to 4.96. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (3.21529, 2.8, 38.5, 4.5594, 0.69384, 2.10201, 0.31811),
    2: (5.21096, 3.571, None, 1.95683, 2.86599, 1.68368, 0.31815),
    3: (8.49737, 4.9593, None, 0.50075, 5.75829, 0.79505, 0.31765),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0028, -1.137e-02, 5.5851e-04, -6.0457e-06),
    2: (-0.1905, 1.3525e-02, -1.1424e-02, 1.142e-03),
    3: (-0.096, -1.9989e-02, -1.3814e-03, 2.5507e-04),
    5: (-2.9771, 4.3512e-02, -1.6218e-02, 0.0),
    7: (0.0, -8.4636e-02, 1.1205e-02, -1.9411e-02),
    8: (-0.2959, -2.4094e-02, -4.743e-04, -1.8561e-03),
    11: (-2.2427, -7.8393e-03, 5.242e-04, -4.277e-05),
    12: (-1.5737, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (8.5026, 0.6, (1.53071, 55.69)),  # 1
        (2.1971, 0.5, (1.63387, 23.38)),
        (2.5878, d3, None),
        (0.0, -0.0989, None),  # 4: stop
        (1.5161, 0.5, (1.53071, 55.69)),  # 5
        (3.262, 0.1, (1.63387, 23.38)),
        (1.4924, 0.5282, None),
        (3.1393, 0.7, (1.53071, 55.69)),
        (-6.2747, d9, None),
        (-5.2682, 1.0, (1.53071, 55.69)),  # 10
        (-2.1837, d11, None),
        (-2.5564, 0.4, (1.53071, 55.69)),
        (1590.4624, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, d15, None),  # 15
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
