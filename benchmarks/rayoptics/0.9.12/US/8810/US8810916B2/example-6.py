"""US8810916B2/example-6: zoom lens, 10 elements, 8.75 to 70.01 mm, f/4.61 to 6.89. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.75, 4.61, 35.345, 0.32, 8.22, 5.61, 1.74, 2.17),
    2: (23.47, 5.77, None, 8.0, 3.12, 3.75, 9.05, 2.57),
    3: (70.01, 6.89, None, 16.69, 0.53, 0.32, 12.22, 3.27),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 5.18448e-06, 0.0),
    10: (-0.519, -1.61816e-04, 0.0),
    12: (0.0, -3.08602e-04, 1.32629e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.922, 0.69, (1.92286, 20.88)),  # 1
        (13.641, 1.85, (1.7432, 49.34)),
        (675.228, d3, None),
        (59.183, 0.63, (1.883, 40.76)),
        (7.791, 1.67, None),  # 5
        (-13.284, 0.63, (1.788, 47.37)),
        (5.291, 1.56, (1.84666, 23.78)),
        (20.508, d8, None),
        (0.0, 0.63, None),  # 9: stop
        (10.563, 1.14, (1.58313, 59.38)),  # 10
        (-88.837, d11, None),
        (22.912, 2.79, (1.497, 81.54)),
        (-5.799, 0.63, (1.883, 40.76)),
        (-8.08, d14, None),
        (76.938, 0.63, (1.92286, 20.88)),  # 15
        (10.966, d16, None),
        (21.041, 1.56, (1.75211, 25.05)),
        (-53.913, 15.64, None),
        (0.0, 1.13, (1.51633, 64.14)),
        (0.0, 1.18, None),  # 20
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
