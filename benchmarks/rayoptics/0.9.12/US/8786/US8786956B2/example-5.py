"""US8786956B2/example-5: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.59. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 18.899, 1.6, 3.5, 2.001437),
    2: (12.728, 3.991, None, 9.079, 3.94, 6.172, 2.002186),
    3: (17.55, 4.586, None, 2.31, 6.44, 10.858, 2.00427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.7827e-05, -3.96739e-07, 1.0401e-09, -2.44027e-12, 4.51134e-15, -4.80714e-18),
    2: (0.0, 8.00729e-05, 7.40588e-08, -2.99427e-09, -6.22485e-12, 1.34619e-14, 1.07821e-16),
    15: (0.0, -1.94917e-04, -5.69038e-07, 4.41353e-09, -5.11978e-10, 9.10268e-12, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (216.715, 2.6, (1.8086, 40.41)),  # 1
        (20.136, 7.623, None),
        (-37.237, 1.447, (1.6968, 55.48)),
        (13.12, 3.785, None),
        (23.177, 5.99, (1.90366, 31.31)),  # 5
        (270.876, d6, None),
        (0.0, 4.043, None),  # 7: stop
        (13.034, 3.998, (1.51823, 58.96)),
        (-51.553, 4.691, None),
        (-15.489, 1.4, (1.91082, 35.25)),  # 10
        (-103.074, 0.3, None),
        (12.464, 0.7, (1.83481, 42.72)),
        (8.887, 4.768, (1.497, 81.61)),
        (-18.089, 0.3, None),
        (112.624, 1.5, (1.58313, 59.38)),  # 15
        (0.0, d16, None),
        (108.106, 0.8, (1.83481, 42.72)),
        (20.891, d18, None),
        (40.627, 3.541, (1.497, 81.61)),
        (-53.205, 12.0, None),  # 20
        (0.0, 3.0, (1.5168, 64.2)),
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
