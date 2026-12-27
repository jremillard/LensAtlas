"""US9285573B2/embodiment-6: zoom lens, 14 elements, 4.645 to 43.623 mm, f/3.2 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27
    1: (4.6449, 3.19972, 42.5729, 0.3, 16.7452, 1.2038, 2.4727, 2.5492, 0.775059),
    2: (14.2406, 4.26584, None, 8.2464, 5.3138, 2.5, 2.5296, 6.5728, 0.758204),
    3: (43.6233, 5.82401, None, 15.8375, 0.3, 4.6538, 10.3801, 3.0, 0.75186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.88394e-04, 4.99032e-05, -1.89039e-06, 3.10733e-08, -1.98706e-10, 0.0),
    8: (0.0, -7.25095e-04, 3.40011e-05, 2.96023e-06, -3.26939e-07, 1.83618e-08, -4.651e-10),
    9: (0.0, -6.24673e-05, 1.0363e-05, -1.79004e-06, 1.74942e-07, -6.10851e-09, 6.48782e-11),
    14: (0.0, -9.96181e-05, 9.15266e-05, -2.3778e-05, 5.74371e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.01627e-03, 7.72953e-05, -1.8683e-06, 8.22156e-07, 2.13081e-07, -2.40496e-08),
    24: (0.0, -6.15277e-05, -2.15138e-06, -9.97641e-07, 3.46774e-09, 0.0, 0.0),
    25: (0.0, 1.92574e-05, -1.75853e-05, -4.83897e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.3656, 0.65, (1.84666, 23.8)),  # 1
        (17.507, 0.01, (1.56732, 42.8)),
        (17.507, 2.3114, (1.497, 81.6)),
        (66.5586, 0.15, None),
        (22.9943, 1.7006, (1.8042, 46.5)),  # 5
        (116.7725, d6, None),
        (423.0652, 0.3, (1.8047, 41)),
        (5.3807, 3.513, None),
        (-13.4968, 0.4, (1.772, 50)),
        (165.157, 0.15, None),  # 10
        (17.7775, 1.0883, (1.94595, 18)),
        (-142.5268, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.186, 2.1726, (1.51845, 70)),
        (-22.5098, 0.7073, None),  # 15
        (7.2658, 2.0739, (1.744, 44.7)),
        (-6.8313, 0.01, (1.56732, 42.8)),
        (-6.8313, 0.3, (1.90366, 31.3)),
        (4.4144, 1.2761, None),
        (13.9652, 0.8622, (1.497, 81.6)),  # 20
        (145.9388, d21, None),
        (139.6945, 0.3, (1.69878, 47.1)),
        (-139.6945, d23, None),
        (19.6977, 1.2989, (1.772, 50)),
        (126.9049, d25, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
