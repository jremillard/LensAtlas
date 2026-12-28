"""US8941925B2/table-1: zoom lens, 13 elements, 4.55 to 134.21 mm, f/3.5 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25, d27
    1: (4.55, 3.5, 40.5, 0.5, 20.406, 3.42, 2.632, 3.0, 1.129086),
    2: (24.71, 5.4, 9.0, 18.747, 7.298, 4.868, 4.525, 10.294, 1.127736),
    3: (134.21, 6.3, 1.7, 31.17, 0.6, 2.22, 17.349, 5.951, 1.13047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.392e-04, -3.614e-06, 7.695e-09, 0.0),
    7: (0.0, 2.671e-04, 6.951e-06, 4.191e-07, 0.0),
    15: (-1.0, -1.01e-04, -7.181e-06, -7.905e-08, -9.87e-08),
    16: (0.0, -7.388e-05, -2.511e-06, -2.285e-06, 0.0),
    22: (0.0, 3.893e-04, 1.268e-04, -1.232e-05, 4.136e-07),
    23: (0.0, 4.992e-04, 7.303e-05, -4.028e-06, 0.0),
    24: (0.0, -3.981e-04, -9.094e-06, -2.257e-07, -1.793e-08),
    25: (0.0, -5.597e-04, -8.508e-06, -5.52e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.191, 1.1, (1.834, 37.3)),  # 1
        (25.314, 4.36, (1.437, 95.1)),
        (-201.636, 0.1, None),
        (24.998, 3.15, (1.59282, 68.6)),
        (221.867, d5, None),  # 5
        (-97.487, 0.7, (1.76802, 49.2)),
        (6.175, 2.52, None),
        (120.0, 1.11, (1.80518, 25.5)),
        (-37.78, 0.89, None),
        (-10.701, 0.6, (1.7725, 49.6)),  # 10
        (16.905, 0.05, None),
        (12.601, 1.66, (1.92286, 20.9)),
        (106.459, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (6.97, 3.1, (1.62041, 60.3)),  # 15
        (-15.974, 0.1, None),
        (23.731, 2.0, (1.59349, 67)),
        (-7.48, 0.5, (1.883, 40.8)),
        (5.742, 0.48, None),
        (7.585, 2.11, (1.48749, 70.4)),  # 20
        (-7.585, d21, None),
        (-14.589, 1.35, (1.4971, 81.6)),
        (24.41, d23, None),
        (13.5, 1.9, (1.54358, 55.7)),
        (71.516, d25, None),  # 25
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d27, None),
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
