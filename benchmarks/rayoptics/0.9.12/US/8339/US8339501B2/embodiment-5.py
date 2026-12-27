"""US8339501B2/embodiment-5: zoom lens, 19 elements, 4.636 to 106.076 mm, f/2.91 to 5.41. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d25, d29, d33
    1: (4.6361, 2.91195, 41.9027, 0.5323, 33.7145, 8.1474, 7.2301, 0.400006),
    2: (22.0631, 3.88567, None, 24.4244, 8.9172, 12.798, 15.3645, 0.405467),
    3: (106.0758, 5.40696, None, 40.8105, 2.0424, 33.8268, 7.7453, 0.378759),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.92281e-04, -4.38768e-06, 6.19331e-08, -5.38323e-10, 1.99361e-12, 0.0, 0.0),
    10: (0.0581002, 1.31353e-04, -3.76307e-07, -2.12284e-07, 8.32103e-09, -1.51984e-10, 0.0, 0.0),
    18: (0.0, -7.13421e-05, 2.82399e-08, 6.52635e-09, -6.6117e-11, 4.26966e-12, -2.39792e-13, -4.42031e-14),
    30: (0.0, 2.32128e-05, 1.75846e-06, 8.39016e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d25, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.417, 1.25, (1.90366, 31.3)),  # 1
        (58.768, 0.01, (1.56732, 42.8)),
        (58.768, 4.097, (1.48749, 70.4)),
        (-373.326, 0.15, None),
        (59.443, 3.206, (1.497, 81.6)),  # 5
        (546.964, 0.15, None),
        (35.102, 3.444, (1.497, 81.6)),
        (95.819, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.359, 4.637, None),  # 10
        (-21.162, 0.7, (1.7725, 49.6)),
        (25.737, 0.01, (1.56732, 42.8)),
        (25.737, 1.225, (1.94595, 18)),
        (74.252, 0.16, None),
        (20.625, 1.484, (1.92286, 20.9)),  # 15
        (84.476, d16, None),
        (0.0, 1.2, None),  # 17: stop
        (14.608, 1.772, (1.58332, 59.1)),
        (-54.741, 4.254, None),
        (20.624, 1.536, (1.60311, 60.7)),  # 20
        (-27.845, 0.01, (1.56732, 42.8)),
        (-27.845, 0.7, (1.8061, 33.3)),
        (14.196, 0.552, None),
        (131.706, 1.375, (1.497, 81.6)),
        (-17.083, d25, None),  # 25
        (20.388, 2.163, (1.60311, 60.7)),
        (-25.57, 0.01, (1.56732, 42.8)),
        (-25.57, 0.6, (1.71736, 29.5)),
        (-140.691, d29, None),
        (241.969, 1.28, (1.5168, 64.2)),  # 30
        (69.18, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d33, None),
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
