"""US12461348B2/example-4: zoom lens, 17 elements, 11.3 to 22 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d23, d27, d30
    1: (11.3, 2.89, 59.44, 29.39, 2.1, 4.88, 1.0, 1.61, 13.5),
    2: (14.97, 2.89, 55.32, 16.54, 2.1, 4.88, 2.19, 6.66, 12.41),
    3: (22.0, 2.89, 44.52, 3.44, 2.53, 4.45, 4.27, 15.52, 10.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.84489e-07, -1.74958e-08, 4.77183e-11, -6.77556e-14, 5.30183e-17, -1.85401e-20),
    2: (-0.916996, 9.24051e-06, -2.08874e-08, 6.43752e-11, -1.33742e-13, 3.26127e-16, -3.48263e-19),
    13: (0.0, -3.08173e-06, -9.07213e-09, 3.76703e-11, -9.38527e-14, 0.0, 0.0),
    20: (0.0, 1.39904e-05, 6.25811e-09, -8.77158e-10, 1.49936e-11, -6.74357e-14, 0.0),
    26: (0.0, 1.02392e-04, -1.8687e-07, -5.03914e-09, 3.67314e-11, -3.01596e-14, 0.0),
    27: (0.0, 1.16632e-04, -1.10396e-08, -7.02472e-09, 5.73923e-11, -1.51353e-13, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d23, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.655, 2.0, (1.55332, 71.7)),  # 1
        (18.553, 10.14, None),
        (43.354, 1.0, (1.963, 24.1)),
        (18.994, 9.15, None),
        (54.034, 1.0, (1.5927, 35.3)),  # 5
        (26.677, 8.97, None),
        (-33.675, 0.8, (1.497, 81.5)),
        (35.482, 6.14, (1.85883, 30)),
        (-84.554, d9, None),
        (0.0, d10, None),  # 10: stop
        (123.998, 1.7, (1.85025, 30.1)),
        (-234.488, d12, None),
        (26.749, 1.0, (1.8081, 22.8)),
        (13.432, 7.73, (1.8061, 40.7)),
        (83.403, 0.67, None),  # 15
        (495.726, 0.5, (2.001, 29.1)),
        (13.374, 4.37, (1.94594, 18)),
        (28.803, 0.1, None),
        (18.829, 6.49, (1.43875, 94.7)),
        (-34.371, 0.1, None),  # 20
        (16.112, 0.5, (2.0509, 26.9)),
        (11.216, 8.27, (1.43875, 94.7)),
        (373.115, d23, None),
        (31.589, 0.9, (1.883, 40.8)),
        (20.666, 4.64, None),  # 25
        (-27.639, 1.2, (1.804, 46.5)),
        (-31.668, d27, None),
        (-110.63, 1.0, (1.8061, 33.3)),
        (-432.539, 6.5, (1.59282, 68.6)),
        (-34.154, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
