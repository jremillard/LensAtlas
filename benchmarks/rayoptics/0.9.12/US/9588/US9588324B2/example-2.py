"""US9588324B2/example-2: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d23
    1: (12.4, 1.8, 45.33, 0.5, 5.85, 8.85, 6.16, 0.5),
    2: (21.04, 2.2, None, 7.82, 4.34, 4.39, 4.39, 7.52),
    3: (35.71, 2.42, None, 12.47, 3.5, 0.85, 2.15, 19.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.02369e-05, -2.18429e-08, 3.90403e-12),
    5: (0.0, 3.19622e-08, 6.95961e-08, 0.0),
    9: (0.0, 1.79252e-05, 5.52627e-08, 0.0),
    12: (0.0, -1.51621e-05, 4.21766e-08, -4.85331e-11),
    13: (0.0, 3.2475e-05, -3.63363e-08, 0.0),
    19: (0.0, 7.92854e-05, 8.94951e-08, 2.0129e-09),
    23: (0.0, -2.79752e-05, 2.03247e-09, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.461, 1.2, (1.92286, 20.88)),  # 1
        (34.871, 5.5, (1.72916, 54.68)),
        (212.024, d3, None),
        (125.211, 0.7, (1.85135, 40.1)),
        (12.98, 6.48, None),  # 5
        (-87.24, 0.7, (1.83481, 42.71)),
        (45.311, 2.54, (1.94595, 17.98)),
        (-68.155, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (20.025, 6.73, (1.7432, 49.34)),
        (-29.647, 0.5, None),
        (34.325, 5.64, (1.51633, 64.14)),
        (-16.45, 0.7, (1.84666, 23.78)),  # 15
        (109.609, 4.79, None),
        (71.118, 0.7, (1.85135, 40.1)),
        (22.294, 5.06, (1.58313, 59.38)),
        (-18.928, d19, None),
        (-24.408, 2.35, (1.94595, 17.98)),  # 20
        (-17.482, 3.31, None),
        (-16.0, 0.8, (1.85135, 40.1)),
        (-70.838, d23, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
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
