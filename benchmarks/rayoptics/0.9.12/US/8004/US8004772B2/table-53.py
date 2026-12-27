"""US8004772B2/table-53: zoom lens, 6 elements, 4.986 to 23.141 mm, f/2.96 to 6.08. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.9861, 2.9552, 39.9116, 14.2276, 2.636, 4.4231, 0.410675),
    2: (11.0001, 4.87262, None, 5.5541, 11.7632, 2.0461, 0.342695),
    3: (23.1414, 6.08135, None, 0.2, 23.2131, 2.6861, 0.37638),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.10895, 9.8011e-04, 5.37935e-06, -3.31816e-06, 2.8255e-07, -9.79287e-09, 1.19194e-10),
    3: (0.0, 3.1662e-04, 4.52889e-06, -2.24766e-06, 1.71664e-07, -5.47562e-09, 6.19684e-11),
    5: (-0.223619, -3.15552e-04, 4.51483e-06, -3.56603e-06, 2.70787e-07, 0.0, 0.0),
    11: (0.0, -5.09159e-04, 3.02877e-06, -1.27336e-06, 1.46792e-07, -1.63257e-09, 0.0),
    12: (0.0, -5.90562e-04, -3.70497e-06, 3.88633e-07, 2.62396e-08, 1.43856e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.70102, 1.06, (1.8528, 39)),  # 1
        (5.57066, 1.504, None),
        (8.68434, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.39069, 2.5, (1.80359, 40.8)),  # 5
        (-70.26053, 0.4, (1.80518, 25.5)),
        (3.79211, 0.4769, None),
        (14.95528, 1.1441, (1.7725, 49.6)),
        (-16.77307, 0.3, None),
        (0.0, d10, None),  # 10: stop
        (75.54035, 1.334, (1.68863, 52.8)),
        (-16.87201, d12, None),
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
