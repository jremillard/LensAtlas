"""US8810916B2/example-1: zoom lens, 8 elements, 8.29 to 24.45 mm, f/4.38 to 6.96. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (8.29, 4.38, 37.465, 15.33, 1.1, 2.81),
    2: (14.24, 5.59, None, 7.4, 3.43, 8.41),
    3: (24.45, 6.96, None, 1.1, 15.13, 3.01),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -1.67789e-03, -2.4804e-05),
    12: (0.0, -8.02769e-04, -1.04031e-05),
    13: (0.0, 6.77098e-05, 0.0),
    14: (0.0, 1.64214e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.436, 0.7, (1.72916, 54.68)),  # 1
        (6.764, 2.29, None),
        (-34.065, 0.7, (1.816, 46.62)),
        (14.728, 0.3, None),
        (12.124, 3.31, (1.78472, 25.68)),  # 5
        (-310.742, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (7.831, 3.31, (1.48749, 70.23)),
        (-17.364, 0.7, (1.84666, 23.78)),
        (-222.131, 0.84, None),  # 10
        (-14.635, 1.38, (1.58913, 61.14)),
        (-7.214, d12, None),
        (-910.702, 0.7, (1.51633, 64.14)),
        (20.976, d14, None),
        (-39.765, 0.99, (1.51823, 58.9)),  # 15
        (-23.239, 16.21, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 1.82, None),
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
