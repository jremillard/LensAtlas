"""US11131837B2/data-3: zoom lens, 15 elements, 14.2 to 27.16 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d21, d25
    1: (14.2, 2.8, 56.72, 24.97, 7.27, 1.0, 5.68),
    2: (20.21, 2.8, 46.95, 8.83, 5.42, 1.89, 12.67),
    3: (27.16, 2.8, 38.54, 0.2, 3.89, 2.28, 21.91),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, -1.18659e-04, -2.12683e-05, 9.37186e-07, -4.09369e-08, 2.88658e-09, -1.3086e-10, 2.00732e-12, 1.15225e-13, -7.69514e-15, 1.41929e-16, 2.45879e-18, -1.55951e-19, 2.63675e-21, -1.63756e-23),
    2: (-0.727604, -1.16239e-04, -1.99811e-05, 1.08712e-06, -7.90673e-08, 2.04095e-09, -3.81958e-10, 5.99838e-11, -4.72019e-12, 1.8866e-13, -3.87844e-16, -3.45283e-16, 1.59811e-17, -2.91325e-19, 1.4289e-21),
    3: (-3272.35, 0.0, -1.0474e-05, 0.0, -7.55756e-09, 0.0, 1.15188e-10, 0.0, -8.90185e-14, 0.0, -3.21263e-16, 0.0, 4.77326e-19, 0.0, -9.11297e-23),
    4: (12.0943, 0.0, -5.91774e-06, 0.0, -6.30846e-09, 0.0, 1.75892e-10, 0.0, -3.26066e-13, 0.0, 2.2897e-16, 0.0, 7.9994e-19, 0.0, -2.38871e-21),
    8: (-2.10745, 0.0, 1.15089e-06, 0.0, -8.59361e-09, 0.0, 7.84776e-11, 0.0, -6.16534e-13, 0.0, 1.28772e-15, 0.0, 0.0, 0.0, 0.0),
    14: (1.86037, 0.0, -1.57353e-05, 0.0, -2.30348e-08, 0.0, -7.74897e-11, 0.0, -1.47092e-13, 0.0, -1.63741e-15, 0.0, 0.0, 0.0, 0.0),
    24: (-5.25994, 0.0, -4.69971e-05, 0.0, 7.24817e-08, 0.0, -9.26476e-10, 0.0, 4.20543e-12, 0.0, -1.00325e-14, 0.0, 0.0, 0.0, 0.0),
    25: (-0.770969, 0.0, -4.49466e-06, 0.0, 8.9609e-08, 0.0, -7.13643e-10, 0.0, 2.53499e-12, 0.0, -3.29543e-15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.639, 2.7, (1.58913, 61.1)),  # 1
        (13.783, 17.67, None),
        (-447.531, 2.0, (1.9027, 31)),
        (72.436, 5.69, None),
        (-73.4, 2.63, (1.603, 65.4)),  # 5
        (27.383, 8.45, (1.91082, 35.3)),
        (-428.225, d7, None),
        (36.941, 3.0, (1.8515, 40.8)),
        (52.397, d9, None),
        (0.0, 3.03, None),  # 10: stop
        (170.003, 1.5, (1.7495, 35.3)),
        (25.098, 4.01, (1.53775, 74.7)),
        (203.344, 1.09, None),
        (27.068, 7.19, (1.43875, 94.7)),
        (-78.231, 0.2, None),  # 15
        (33.314, 4.5, (2.001, 29.1)),
        (-86.24, 1.0, (1.59551, 39.2)),
        (20.864, 2.07, None),
        (29.03, 7.73, (1.497, 81.5)),
        (-15.59, 1.35, (1.85896, 22.7)),  # 20
        (-36.456, d21, None),
        (-35.563, 2.73, (1.95906, 17.5)),
        (-22.41, 0.47, None),
        (-66.043, 0.8, (1.9027, 31)),
        (28.662, d25, None),  # 25
        (92.094, 9.79, (1.497, 81.5)),
        (-41.934, 13.76, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
