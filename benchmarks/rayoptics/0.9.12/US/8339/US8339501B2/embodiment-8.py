"""US8339501B2/embodiment-8: zoom lens, 18 elements, 4.634 to 106.096 mm, f/2.9 to 5.49. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d25, d29, d31
    1: (4.6338, 2.89777, 42.0388, 0.5323, 33.5403, 8.6948, 7.8732, 0.900734),
    2: (22.0471, 3.84034, None, 24.5469, 8.7735, 12.4808, 16.2761, 0.90132),
    3: (106.0956, 5.48947, None, 40.6658, 2.0424, 35.391, 8.2887, 0.886141),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.92281e-04, -4.38768e-06, 6.19331e-08, -5.38323e-10, 1.99361e-12, 0.0, 0.0),
    10: (0.0581002, 1.42092e-04, -6.2039e-07, -1.89571e-07, 7.66126e-09, -1.41926e-10, 0.0, 0.0),
    18: (0.0, -7.37751e-05, -1.80497e-07, 7.216e-09, 2.49759e-10, 1.93501e-11, 2.16158e-14, -1.01692e-13),
}  # fmt: skip


def rows(d8, d16, d25, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (155.964, 1.25, (1.90366, 31.3)),  # 1
        (58.97, 0.01, (1.56732, 42.8)),
        (58.97, 4.097, (1.48749, 70.4)),
        (-384.483, 0.15, None),
        (58.836, 3.206, (1.497, 81.6)),  # 5
        (484.128, 0.15, None),
        (34.505, 3.444, (1.497, 81.6)),
        (91.198, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.407, 4.637, None),  # 10
        (-20.991, 0.7, (1.7725, 49.6)),
        (25.059, 0.01, (1.56732, 42.8)),
        (25.059, 1.225, (1.94595, 18)),
        (71.587, 0.16, None),
        (20.556, 1.484, (1.92286, 20.9)),  # 15
        (83.831, d16, None),
        (0.0, 1.2, None),  # 17: stop
        (14.4, 1.772, (1.58332, 59.1)),
        (-56.819, 3.653, None),
        (20.569, 1.536, (1.60311, 60.7)),  # 20
        (-28.25, 0.01, (1.56732, 42.8)),
        (-28.25, 0.7, (1.8061, 33.3)),
        (14.2, 0.552, None),
        (203.517, 1.375, (1.497, 81.6)),
        (-16.394, d25, None),  # 25
        (20.747, 2.163, (1.60311, 60.7)),
        (-24.832, 0.01, (1.56732, 42.8)),
        (-24.832, 0.6, (1.71736, 29.5)),
        (-132.335, d29, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
