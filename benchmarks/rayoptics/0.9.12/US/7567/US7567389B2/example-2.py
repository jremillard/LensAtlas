"""US7567389B2/example-2: zoom lens, 8 elements, 3.753 to 18.012 mm, f/3.5 to 5.62. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d7, d10, d15, d17, d19
    1: (3.753, 3.5, 38.606, 6.5185, 0.4537, 7.1185, 1.3006, 6.4587, 0.498738),
    2: (8.256, 4.1, 18.484, 3.1557, 3.8165, 3.7557, 6.4932, 4.6289, 0.497337),
    3: (18.012, 5.625, 8.79, 0.4, 6.5722, 1.0, 12.8495, 1.0283, 0.492502),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.1719e-04, -2.6099e-05, 8.0678e-07, -2.0214e-08),
    7: (0.0, 1.83e-04, -7.4218e-07, 2.3925e-07, -1.4574e-08),
    12: (0.0, -1.7614e-03, 4.0759e-04, -1.1872e-04, 1.7455e-05),
    13: (0.0, 2.3644e-03, 6.7233e-04, -1.9906e-04, 3.1381e-05),
    16: (0.0, -1.1632e-03, 2.2322e-04, -2.3575e-05, 1.0245e-06),
    17: (0.0, -1.4103e-03, 2.8719e-04, -2.4904e-05, 9.9023e-07),
}  # fmt: skip


def rows(d4, d7, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.94, 0.7, (1.8047, 40.95)),  # 1
        (6.209, 3.35, None),
        (0.0, 7.8, (1.90366, 31.31)),
        (0.0, d4, None),
        (10.302, 0.4, (1.8061, 33.27)),  # 5
        (4.723, 2.6, (1.76802, 49.23)),
        (-16.036, d7, None),
        (-12.336, 1.3, (1.92286, 20.88)),
        (-4.347, 0.4, (1.83481, 42.72)),
        (9.704, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (3.807, 1.8, (1.58913, 61.24)),
        (-8.071, 0.1, None),
        (51.538, 1.5, (1.84666, 23.78)),
        (3.82, d15, None),  # 15
        (21.215, 1.7, (1.53048, 55.72)),
        (-10.754, d17, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d19, None),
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
