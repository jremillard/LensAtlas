"""US7599125B2/example-3: zoom lens, 10 elements, 5.06 to 17.87 mm, f/3.5 to 5.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d19, d21
    1: (5.06, 3.5, 41.575, 0.6, 9.17, 7.6, 2.83, 2.7),
    2: (9.48, 4.33, None, 6.15, 3.59, 5.3, 5.21, 2.65),
    3: (17.87, 5.1, None, 9.2, 0.6, 1.0, 9.73, 2.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.19694e-05, 6.00438e-07, 1.53861e-08, 1.54759e-10),
    6: (0.0, 1.51443e-06, 4.5656e-07, 3.3003e-08, -2.51577e-10),
    7: (0.0, 1.5484e-04, 9.42798e-06, -2.5722e-07, -2.6192e-10),
    8: (0.0, 4.95303e-05, 2.87644e-06, 6.73812e-07, -3.11395e-08),
    13: (0.0, -8.69262e-04, -3.62744e-06, -1.10037e-06, -1.0077e-07),
    14: (0.0, -1.5409e-04, 7.57294e-06, -2.53811e-06, -1.37217e-08),
    21: (0.0, -2.73852e-04, 1.78364e-05, -1.06297e-06, 2.35404e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.411, 0.7, (2.00069, 25.46)),  # 1
        (9.0, 2.5, None),
        (0.0, 8.2, (1.834, 37.16)),
        (0.0, 0.15, None),
        (23.719, 2.45, (1.7433, 49.33)),  # 5
        (-13.462, d6, None),
        (-12.333, 0.7, (1.83481, 42.71)),
        (31.79, 0.35, None),
        (192.258, 1.8, (1.92286, 20.88)),
        (-13.872, 0.6, (1.883, 40.76)),  # 10
        (-175.193, d11, None),
        (0.0, d12, None),  # 12: stop
        (8.371, 2.49, (1.497, 81.54)),
        (-13.181, 0.15, None),
        (54.831, 2.96, (1.497, 81.54)),  # 15
        (-12.842, 0.15, None),
        (9.595, 2.98, (1.497, 81.54)),
        (-32.221, 0.55, (2.00069, 25.46)),
        (4.464, d19, None),
        (24.03, 1.8, (1.68893, 31.16)),  # 20
        (-23.344, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 25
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
