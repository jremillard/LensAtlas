"""US8000025B2/table-14: zoom lens, 11 elements, 4.299 to 47.396 mm, f/3.28 to 5.13. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.2986, 3.28208, 42.0251, 0.305, 15.5017, 3.8901, 3.6538, 0.874071),
    2: (13.8551, 4.2453, None, 8.8771, 5.0021, 3.686, 8.5042, 0.86173),
    3: (47.3961, 5.13352, None, 18.0441, 1.24, 12.7948, 2.9441, 0.874292),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -8.24968e-04, -1.09073e-06, 2.17711e-05, -5.02279e-06, 2.35314e-07, 1.63202e-07, -1.54658e-08),
    15: (0.0, 1.49679e-03, 1.3124e-04, 1.4607e-06, -1.18079e-06, -9.13721e-08, 2.62896e-07, -2.45633e-08),
    20: (0.0, -7.69541e-04, 7.69065e-05, -1.40933e-05, 9.19495e-07, -1.81967e-08, -1.78801e-09, 7.53515e-11),
    21: (0.0, -7.47072e-04, 4.18687e-05, -9.53545e-06, 6.77844e-07, -2.96255e-08, 8.034e-11, 2.04568e-11),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.834, 0.75, (1.84666, 23.8)),  # 1
        (19.106, 0.01, (1.56732, 42.8)),
        (19.106, 2.85, (1.497, 81.6)),
        (101.864, 0.15, None),
        (20.12, 2.179, (1.72916, 54.7)),  # 5
        (67.88, d6, None),
        (48.573, 0.4, (1.883, 40.8)),
        (5.258, 2.883, None),
        (-30.097, 0.4, (1.7859, 43.9)),
        (11.972, 0.464, None),  # 10
        (10.02, 1.389, (1.94595, 18)),
        (45.193, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.072, 1.854, (1.51835, 70.3)),
        (-14.78, 1.106, None),  # 15
        (10.461, 0.4, (1.80518, 25.5)),
        (3.453, 0.45, None),
        (4.629, 1.001, (1.60342, 38)),
        (7.268, d19, None),
        (12.443, 1.577, (1.51835, 70.3)),  # 20
        (-178.174, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
