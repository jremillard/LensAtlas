"""US8203799B2/example-16: zoom lens, 9 elements, 6.22 to 18.595 mm, f/3.12 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.21961, 3.116, 35.0, 11.4437, 4.52788, 2.18372),
    2: (10.7392, 4.3832, 19.6, 5.81199, 5.67324, 6.6656),
    3: (18.59456, 5.9, 11.3, 0.3, 15.58729, 2.27378),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.4957e-04, 5.9841e-06, 4.4992e-07),
    6: (0.0, -1.2452e-04, 0.0, 0.0),
    8: (-1.2598, -1.1437e-03, 1.8648e-05, 4.954e-07),
    9: (-1.8866, 2.3465e-04, 3.5155e-06, 1.0995e-07),
    10: (-1.0, 1.757e-04, -2.5719e-06, 3.2121e-07),
    17: (0.0, -9.1445e-05, -1.4656e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.8026, 0.8, (1.7725, 49.6)),  # 1
        (9.2873, 1.8, None),
        (0.0, 7.0, (1.90366, 31.31)),
        (0.0, 0.3, None),
        (27.6354, 0.7, (1.53071, 55.69)),  # 5
        (24.5525, 0.35, (1.7629, 15.8)),
        (178.1062, 0.6, (1.53071, 55.69)),
        (13.8043, d8, None),
        (7.307, 1.8, (1.8061, 40.92)),
        (-22.2795, 0.1, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (6.8649, 1.2, (1.741, 52.64)),
        (-73.943, 0.4, (1.84666, 23.78)),
        (4.1446, d14, None),
        (-311.5513, 0.6, (1.58313, 59.38)),  # 15
        (12.1293, d16, None),
        (11.3795, 2.0, (1.8061, 40.92)),
        (-29.3636, 2.9706, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.38967, None),  # 20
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
