"""US8988783B2/example-4: zoom lens, 14 elements, 12.24 to 39.2 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d21
    1: (12.24, 2.88, 44.39, 0.9821, 20.3546, 1.5, 6.2198),
    2: (21.83, 2.88, None, 5.0058, 6.714, 7.1013, 10.7835),
    3: (39.2, 2.88, None, 26.4528, 1.0026, 11.4467, 13.6202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.5174e-05, -4.1276e-08, -2.7763e-12, 1.5368e-13),
    5: (0.0466, -2.8486e-07, -4.267e-08, 1.2852e-09, -1.1918e-11),
    12: (-1.4129, -1.6864e-06, 5.9052e-08, -1.2963e-09, -1.7099e-12),
    13: (0.0, 3.2969e-05, 3.0465e-08, -1.2082e-09, -2.6665e-12),
    18: (-1.1239, 4.4785e-06, 5.3666e-09, 3.0467e-11, 3.5774e-13),
    19: (0.0, -5.4311e-06, 2.4674e-08, 7.9285e-10, -6.387e-12),
}  # fmt: skip


def rows(d3, d10, d18, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.1051, 2.4, (1.92286, 18.9)),  # 1
        (43.3094, 7.144, (1.788, 47.37)),
        (189.346, d3, None),
        (196.1239, 1.5, (1.7432, 49.29)),
        (12.5, 8.295, None),  # 5
        (-23.1998, 1.2, (1.497, 81.54)),
        (23.1732, 4.491, (1.84666, 23.78)),
        (-64.5591, 1.555, None),
        (-22.5326, 1.1, (2.00069, 25.46)),
        (-42.2763, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (28.6099, 3.896, (1.58313, 59.38)),
        (-149.8082, 3.53, None),
        (75.1445, 4.091, (1.497, 81.54)),
        (-32.4822, 0.15, None),  # 15
        (43.0742, 1.0, (1.80518, 25.42)),
        (16.0902, 8.254, (1.497, 81.54)),
        (-25.9149, d18, None),
        (231.2549, 0.92, (1.8061, 40.88)),
        (13.3156, 1.736, (1.94595, 17.98)),  # 20
        (18.103, d21, None),
        (59.1969, 1.8, (1.92286, 18.9)),
        (40.2475, 5.903, (1.64, 60.08)),
        (-33.2831, 13.4609, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 0.8, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
