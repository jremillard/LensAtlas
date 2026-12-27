"""US8004772B2/table-23: zoom lens, 8 elements, 4.673 to 25.833 mm, f/2.95 to 7.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.6725, 2.9473, 42.6119, 13.7226, 2.3123, 4.008, 0.405568),
    2: (10.3808, 4.77127, None, 4.3, 9.1093, 3.7965, 0.365651),
    3: (25.8329, 7.24009, None, 0.2, 26.0977, 0.7195, 0.385516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.58085e-06, 1.28804e-06, -2.45481e-08, -7.28916e-12, 0.0, 0.0),
    2: (-1.52889, 9.08403e-04, 1.00563e-05, -3.70044e-06, 2.8859e-07, -9.37676e-09, 1.08272e-10),
    3: (0.0, 1.17643e-04, 7.85565e-06, -2.35722e-06, 1.72387e-07, -5.38158e-09, 6.18075e-11),
    5: (0.0, -6.97064e-04, 1.09037e-06, -9.75291e-06, 2.43347e-06, -3.2081e-07, 1.65049e-08),
    14: (0.0, 3.07888e-04, -5.28977e-05, 1.68576e-06, 1.34836e-09, 1.29575e-10, 0.0),
    15: (0.0, 5.47465e-04, -5.13331e-05, 1.0729e-06, 4.69963e-08, -1.02369e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.491, 1.06, (1.85976, 40.6)),  # 1
        (5.384, 1.732, None),
        (9.163, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (4.981, 1.55, (1.80434, 40.8)),  # 5
        (117.925, 0.15, None),
        (13.417, 1.05, (1.72916, 54.7)),
        (-22.364, 0.01, (1.56732, 42.8)),
        (-22.364, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (17.499, 1.03, (1.6968, 55.5)),
        (-27.915, 0.4, None),
        (0.0, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.307, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
