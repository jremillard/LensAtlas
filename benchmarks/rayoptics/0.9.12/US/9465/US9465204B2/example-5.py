"""US9465204B2/example-5: zoom lens, 7 elements, 14.37 to 41.394 mm, f/3.71 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.37, 3.707, 41.55, 19.793, 1.831, 7.152),
    2: (24.361, 4.483, None, 8.008, 6.211, 10.266),
    3: (41.394, 5.828, None, 0.908, 13.087, 14.865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.3367e-05, -2.5655e-07, 8.0868e-10, 0.0),
    2: (0.0, -4.4507e-05, -2.7242e-07, -7.2137e-09, 0.0),
    3: (0.0, -4.9213e-05, 0.0, 0.0, 0.0),
    4: (0.0, -5.7e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.2138e-05, 0.0, 0.0, 0.0),
    6: (0.0, 3.7409e-06, 2.5909e-08, 0.0, 0.0),
    10: (0.0, 1.8e-04, 2.1105e-06, -7e-09, 0.0),
    11: (0.0, -4.7516e-06, -9.9206e-06, 5.182e-07, -9.8198e-09),
    12: (0.0, -4.9496e-07, -6.6995e-06, 2.9424e-07, -5.4932e-09),
    13: (0.0, -2e-05, 8.4626e-08, 3.4e-09, -3.6422e-11),
    14: (0.0, -1.1571e-05, -2.7433e-07, 7.3343e-09, -4.8697e-11),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-461.393, 0.8, (1.864, 40.58)),  # 1
        (11.063, 2.637, None),
        (18.993, 2.251, (1.92286, 20.88)),
        (46.13, d4, None),
        (11.342, 1.969, (1.75501, 51.16)),  # 5
        (81.309, 1.264, None),
        (0.0, 2.052, None),  # 7: stop
        (24.185, 0.4, (1.6668, 33.05)),
        (6.053, 3.389, (1.55332, 71.68)),
        (200.0, d10, None),  # 10
        (282.863, 0.5, (1.53071, 55.69)),
        (13.402, d12, None),
        (156.989, 3.483, (1.76802, 49.24)),
        (-29.889, 14.059, None),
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
