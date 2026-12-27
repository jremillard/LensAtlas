"""US8000025B2/table-17: zoom lens, 10 elements, 4.3 to 47.403 mm, f/3.31 to 4.99. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d17, d19, d21
    1: (4.2999, 3.3104, 41.525, 0.305, 15.6017, 4.8012, 3.5048, 0.871397),
    2: (13.8718, 4.20958, None, 9.1454, 5.0041, 3.7877, 8.6189, 0.886372),
    3: (47.4034, 4.99163, None, 18.3495, 1.24, 12.7923, 2.8954, 0.870061),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -6.98798e-04, -3.07231e-05, 4.14892e-05, -7.1936e-06, 8.33698e-08, 1.67474e-07, -1.49651e-08),
    15: (0.0, 1.02954e-03, 2.16803e-04, -3.21361e-05, 3.94649e-06, 2.58926e-07, -6.31197e-09, -3.45461e-09),
    18: (0.0, -2.31301e-04, -3.30169e-05, -5.02139e-06, 7.52561e-07, -5.25403e-08, 2.01872e-09, -4.40237e-11),
    19: (0.0, -5.07083e-04, 2.66686e-05, -1.42819e-05, 1.13449e-06, -2.14192e-08, -1.36032e-09, 4.60748e-11),
}  # fmt: skip


def rows(d6, d12, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.821, 0.75, (1.84666, 23.8)),  # 1
        (19.802, 0.01, (1.56732, 42.8)),
        (19.802, 2.841, (1.497, 81.6)),
        (132.379, 0.15, None),
        (19.708, 2.19, (1.72916, 54.7)),  # 5
        (63.771, d6, None),
        (46.496, 0.4, (1.883, 40.8)),
        (5.159, 2.99, None),
        (-26.757, 0.4, (1.7859, 43.9)),
        (13.206, 0.408, None),  # 10
        (10.127, 1.34, (1.94595, 18)),
        (46.546, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.69, 2.114, (1.51835, 70.3)),
        (-14.238, 1.13, None),  # 15
        (6.946, 0.919, (1.94595, 18)),
        (3.99, d17, None),
        (11.88, 1.577, (1.51835, 70.3)),
        (-613.122, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
