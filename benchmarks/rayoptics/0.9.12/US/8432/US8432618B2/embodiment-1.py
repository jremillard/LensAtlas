"""US8432618B2/embodiment-1: zoom lens, 11 elements, 4.751 to 82.62 mm, f/2.92 to 4.26. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.751, 2.92486, 38.5676, 0.6, 27.7961, 5.4844, 6.5511, 0.895826),
    2: (30.0025, 3.57246, None, 23.5768, 5.1165, 6.8655, 12.7118, 0.869748),
    3: (82.6202, 4.25648, None, 31.3391, 2.1, 18.4089, 4.6022, 0.843172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.19861e-07, 1.19643e-06, -1.99492e-08, 9.22946e-11),
    7: (0.0, -2.80307e-05, -2.5061e-06, 2.50202e-07, -5.28542e-09),
    15: (0.0, -4.71331e-04, -5.18201e-06, -8.11898e-07, 1.27773e-08),
    18: (0.0, -1.57275e-05, 1.25521e-06, -1.76417e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.95131, 1.15, (1.84666, 23.8)),  # 1
        (35.22252, 5.331, (1.497, 81.6)),
        (-329.0392, 0.15, None),
        (30.25473, 3.4, (1.72916, 54.7)),
        (74.29786, d5, None),  # 5
        (86.76676, 1.4, (1.8047, 41)),
        (7.17138, 4.153, None),
        (-28.12858, 0.8, (1.7725, 49.6)),
        (14.932, 0.8017, None),
        (15.09606, 2.1, (1.92286, 20.9)),  # 10
        (448.3589, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.83784, 2.0, (1.497, 81.6)),
        (92.77361, 2.6, None),
        (12.04701, 1.7, (1.74993, 45.4)),  # 15
        (-11.68449, 0.45, (1.8061, 33.3)),
        (8.69889, d17, None),
        (15.03761, 2.9, (1.60602, 57.4)),
        (-11.34538, 0.55, (1.68893, 31.2)),
        (-43.3535, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
