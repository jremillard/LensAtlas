"""US8004772B2/table-29: zoom lens, 6 elements, 4.218 to 19.866 mm, f/2.92 to 6.16. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.2182, 2.9181, 45.5442, 14.1856, 2.161, 3.7591, 0.898428),
    2: (10.9848, 4.94788, None, 3.9014, 11.4996, 1.6955, 0.857649),
    3: (19.8661, 6.15928, None, 0.2, 19.9321, 1.6476, 0.898928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.04043e-06, 8.38044e-08, 3.68394e-10, 1.11988e-11, 0.0, 0.0),
    2: (-1.14246, 9.52084e-04, 1.16305e-05, -3.37781e-06, 2.84249e-07, -9.68993e-09, 1.17859e-10),
    3: (0.0, 2.77587e-04, 7.49692e-06, -2.20563e-06, 1.70898e-07, -5.50993e-09, 6.41238e-11),
    5: (-0.243504, -3.613e-04, 1.01452e-05, -3.95475e-06, 2.05823e-07, 0.0, 0.0),
    12: (0.0, -3.11808e-04, 1.60552e-05, -9.71795e-07, 2.22891e-07, -2.85194e-09, 0.0),
    13: (0.0, 3.67285e-05, -1.4833e-05, 2.12933e-06, 5.52463e-08, 2.05349e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.05, 1.06, (1.8528, 39)),  # 1
        (5.462, 1.504, None),
        (8.606, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.367, 2.5, (1.80359, 40.8)),  # 5
        (-67.535, 0.0, None),
        (-67.535, 0.4, (1.80518, 25.5)),
        (3.801, 0.477, None),
        (12.232, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (145.661, 1.334, (1.60602, 57.4)),
        (-11.92, d13, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
