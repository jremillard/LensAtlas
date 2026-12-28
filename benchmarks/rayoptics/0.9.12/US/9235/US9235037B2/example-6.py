"""US9235037B2/example-6: zoom lens, 7 elements, 12.24 to 39.2 mm, f/3.6 to 5.64. RayOptics 0.9.12.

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
    1: (12.24, 3.596, 45.95, 21.113, 1.672, 7.128),
    2: (21.899, 4.202, 25.65, 8.132, 6.263, 10.401),
    3: (39.2, 5.642, 15.0, 0.981, 13.071, 16.879),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.2661e-05, -3.8964e-08, 4.7185e-10),
    2: (0.0, -7.5506e-05, 8.1074e-08, 0.0),
    3: (0.0, 2.8136e-05, 5.889e-07, 0.0),
    4: (0.0, 1.4019e-05, 4.7514e-07, 0.0),
    5: (0.0, -6.2463e-05, 2.8943e-08, -3.4348e-09),
    6: (0.0, 7.5963e-05, -1.5625e-07, 0.0),
    10: (0.0, -2.999e-05, 1.0192e-06, 0.0),
    11: (0.0, -8e-05, 0.0, 0.0),
    12: (0.0, -3.0829e-05, -1.3812e-06, 0.0),
    13: (0.0, 6.2013e-05, 1.45e-08, 0.0),
    14: (0.0, 7.6527e-05, 4.1021e-08, 6.2359e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-43.488, 0.8, (1.8208, 42.71)),  # 1
        (11.867, 3.936, None),
        (37.343, 2.186, (1.92286, 20.88)),
        (1263.052, d4, None),
        (11.23, 2.998, (1.60224, 55.05)),  # 5
        (-40.577, 1.0, None),
        (0.0, 2.21, None),  # 7: stop
        (26.346, 0.4, (1.8061, 33.27)),
        (7.205, 3.368, (1.497, 81.54)),
        (-43.916, d10, None),  # 10
        (28.133, 0.5, (1.80139, 45.45)),
        (10.777, d12, None),
        (-51.856, 4.094, (1.72903, 54.04)),
        (-16.091, 14.311, None),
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
