"""US10606047B2/example-4: zoom lens, 17 elements, 16.4 to 34 mm, f/2.87 to 2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d15, d23, d31
    1: (16.4, 2.87, 53.8, 28.962, 3.148, 12.502, 27.995),
    2: (24.5, 2.89, None, 11.435, 10.508, 5.922, 37.306),
    3: (34.0, 2.86, None, 2.0, 13.742, 1.2, 50.547),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.21819e-09, 2.61986e-09, -6.79605e-12, 7.09724e-15),
    2: (-1.0, 5.03399e-06, 1.70596e-10, 4.14609e-11, -1.35933e-13),
    3: (0.0, -3.36707e-06, -3.5858e-09, 1.66952e-11, -1.07642e-13),
    23: (0.0, -2.16204e-06, -4.20097e-10, 7.89073e-13, 2.88415e-14),
    31: (0.0, 1.52012e-05, 1.66306e-08, -6.37611e-12, 6.87116e-14),
}  # fmt: skip


def rows(d8, d15, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (158.26471, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 12.506, None),
        (-100.68692, 1.7, (1.7669, 46.9)),
        (294.38156, 2.036, None),
        (-112.13035, 1.7, (1.497, 81.7)),  # 5
        (85.46589, 1.795, None),
        (62.15225, 4.834, (1.7552, 27.6)),
        (-152.76455, d8, None),
        (51.34147, 5.247, (1.57957, 53.7)),
        (-148.40876, 0.1, None),  # 10
        (52.00686, 1.4, (1.84666, 23.8)),
        (20.66855, 4.835, (1.60342, 38)),
        (70.71894, 6.055, None),
        (43.27867, 4.209, (1.497, 81.7)),
        (-204.02511, d15, None),  # 15
        (0.0, 3.263, None),  # 16: stop
        (-48.97633, 1.0, (1.804, 46.6)),
        (-483.4784, 0.1, None),
        (123.6866, 2.687, (1.84666, 23.8)),
        (-137.51585, 2.0, None),  # 20
        (-144.72303, 1.0, (1.804, 46.6)),
        (31.48383, 3.234, (1.80518, 25.4)),
        (87.19368, d23, None),
        (29.45649, 7.615, (1.497, 81.7)),
        (-43.56074, 0.1, None),  # 25
        (57.11501, 6.954, (1.5168, 63.9)),
        (-29.4669, 2.0, (1.902, 25.3)),
        (475.53687, 5.53, (1.58144, 41)),
        (-30.77992, 0.113, None),
        (-30.54254, 2.0, (1.80604, 40.7)),  # 30
        (-129.81226, d31, None),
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
