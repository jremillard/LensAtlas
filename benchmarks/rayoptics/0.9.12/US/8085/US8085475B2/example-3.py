"""US8085475B2/example-3: zoom lens, 15 elements, 7.201 to 13.603 mm, f/4.04 to 4.14. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d13, d21, d23, d26
    1: (7.2009, 4.03569, 58.9271, 18.026, 1.7982, 2.4078, 4.9978, 15.382691),
    2: (9.9186, 3.88161, None, 8.4931, 2.1728, 1.7, 11.2027, 15.381073),
    3: (13.603, 4.1387, None, 1.446, 1.671, 1.7108, 18.176, 15.385879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.549068, -1.42254e-05, -1.04715e-07, -1.46986e-10, 3.11013e-12, -2.87242e-14),
    26: (0.0, 8.232e-05, -7.52604e-08, 6.50947e-09, -9.16057e-11, 4.80195e-13),
}  # fmt: skip


def rows(d9, d13, d21, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.4478, 2.0, (1.8042, 46.5)),  # 1
        (18.875, 7.3489, None),
        (27.7575, 1.9278, (1.8042, 46.5)),
        (16.4288, 3.2684, None),
        (19.6, 1.55, (1.8047, 41)),  # 5
        (10.8997, 7.7233, None),
        (-225.1144, 1.8931, (1.497, 81.6)),
        (16.3206, 3.9917, (1.8061, 33.3)),
        (57.9991, d9, None),
        (18.8477, 0.7, (1.72342, 38)),  # 10
        (6.2304, 2.3685, (1.684, 31.3)),
        (115.5449, 1.707, None),
        (0.0, d13, None),  # 13: stop
        (0.0, 0.7, (1.84666, 23.8)),
        (13.7124, 4.7804, (1.51823, 59)),  # 15
        (-15.0169, 1.1369, None),
        (-8.8294, 0.8, (1.5168, 64.2)),
        (104.2775, 3.148, (1.497, 81.6)),
        (-12.2186, 0.2, None),
        (33.4576, 3.2883, (1.497, 81.6)),  # 20
        (-21.1235, d21, None),
        (30.9438, 1.0, (1.58144, 40.9)),
        (19.5296, d23, None),
        (-73.9142, 1.0, (1.80518, 25.5)),
        (123.3443, 3.4137, (1.525, 70.3)),  # 25
        (-19.502, d26, None),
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
