"""US8203799B2/example-18: zoom lens, 7 elements, 6.212 to 18.598 mm, f/2.88 to 5.9. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.2118, 2.8769, 35.0, 1.18137, 10.73328, 1.4838, 5.97977),
    2: (10.7286, 4.0588, 20.4, 2.58778, 4.43577, 8.38483, 3.96908),
    3: (18.5975, 5.9, 12.0, 1.0, 0.3, 16.0826, 1.99542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -3.1727e-04, 1.8871e-05, -1.0746e-07, 0.0),
    8: (1.3434, -9.2204e-04, 3.232e-05, 2.5207e-06, -8.7542e-08),
    9: (-1.2776, -5.143e-04, 3.7208e-05, -6.3364e-08, 0.0),
    10: (-1.8025, 3.9235e-04, -1.1264e-04, -6.7804e-06, 0.0),
    11: (-1.0, -1.4207e-03, -1.0773e-05, -2.4151e-06, 0.0),
    13: (-0.3324, -3.2536e-04, 4.6645e-05, 1.4331e-05, 0.0),
    14: (-0.8736, 4.163e-03, 1.4286e-04, 3.5255e-05, 0.0),
    16: (-0.9768, -2.4685e-04, 8.1195e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.1968, 0.8, (1.801, 34.97)),  # 1
        (13.1051, 2.2, None),
        (0.0, 7.0, (1.90366, 31.31)),
        (0.0, 0.15, None),
        (18.2265, 2.0, (1.572, 33.8)),  # 5
        (515.9359, d6, None),
        (-24.3306, 0.7, (1.53071, 55.69)),
        (12.1202, 0.6, (1.63387, 23.38)),
        (22.3712, d9, None),
        (4.9623, 1.2, (1.7859, 44.2)),  # 10
        (-91.4478, 0.1, None),
        (0.0, 0.2, None),  # 12: stop
        (5.3649, 1.2, (2.10223, 16.77)),
        (2.9524, d14, None),
        (412.8154, 2.1, (1.7432, 49.34)),  # 15
        (-16.1981, d16, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39108, None),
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
