"""US10310255B2/table-1: zoom lens, 12 elements, 16.27 to 76.8 mm, f/2.47 to 4.82. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d22, d24
    1: (16.27, 2.47, 34.88, 0.93, 24.25, 3.0, 6.68, 5.6, 3.0),
    2: (35.14, 3.61, 21.24, 8.87, 10.03, 6.39, 7.61, 3.66, 9.5),
    3: (76.8, 4.82, 10.09, 21.93, 0.5, 10.92, 9.22, 2.63, 13.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.40692e-06, 3.60609e-08, -1.97094e-10, 3.38368e-13),
    5: (0.0, 7.32208e-06, 6.49797e-08, 2.33582e-10, 6.4187e-13),
    10: (0.0, -3.79789e-06, -9.11913e-08, -3.88973e-10, 0.0),
    11: (0.0, 3.76884e-05, 0.0, 0.0, 0.0),
    17: (0.0, 4.20034e-06, -2.07222e-07, 1.60552e-08, 0.0),
    19: (0.0, 6.13111e-05, -3.40689e-06, 4.89211e-08, -4.30254e-10),
    20: (0.0, 9.93069e-05, -3.63784e-06, 3.199e-08, 0.0),
    24: (0.0, -4.78063e-05, 1.11021e-07, -6.81571e-10, 2.57709e-12),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.29, 1.2, (1.95906, 17.5)),  # 1
        (35.151, 4.66, (1.7725, 49.6)),
        (357.66, d3, None),
        (356.906, 1.5, (1.85135, 40.1)),
        (16.592, 5.8, None),  # 5
        (-37.125, 1.0, (1.6968, 55.5)),
        (67.818, 0.1, None),
        (29.865, 2.05, (1.95906, 17.5)),
        (101.594, d9, None),
        (18.963, 1.76, (1.85135, 40.1)),  # 10
        (48.957, 0.3, None),
        (11.636, 4.03, (1.497, 81.5)),
        (-76.754, 0.3, None),
        (23.795, 0.8, (2.001, 29.1)),
        (9.332, 0.88, None),  # 15
        (16.103, 1.8, (1.55332, 71.7)),
        (-163.434, 0.8, None),
        (0.0, d18, None),  # 18: stop
        (931.557, 1.0, (1.85135, 40.1)),
        (26.253, d20, None),  # 20
        (65.068, 3.33, (1.744, 44.8)),
        (-22.74, d22, None),
        (-17.214, 1.3, (1.6935, 53.2)),
        (-182.046, d24, None),
        (0.0, 1.03, (1.51633, 64.1)),  # 25
        (0.0, 1.49, None),
        (0.0, 0.92, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
