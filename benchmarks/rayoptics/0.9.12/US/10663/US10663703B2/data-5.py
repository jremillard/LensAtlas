"""US10663703B2/data-5: zoom lens, 22 elements, 24.69 to 67.88 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d19, d41
    1: (24.69, 2.91, 41.23, 1.0, 7.92, 11.27, 5.82, 13.49),
    2: (37.63, 2.91, 29.9, 11.43, 7.31, 6.48, 3.04, 22.31),
    3: (67.88, 2.91, 17.68, 27.77, 6.15, 2.0, 1.0, 35.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.5066e-06, -2.36907e-08, 8.82428e-11, -1.73833e-13, 1.29082e-16),
    7: (0.0, 3.52537e-06, -6.3532e-09, -8.56403e-12, 5.55051e-13, 0.0),
    11: (0.0, 5.48818e-06, -9.39086e-09, -9.50083e-12, 2.8142e-13, 0.0),
    12: (0.0, 5.86964e-06, -2.26952e-08, 4.62209e-11, 1.89723e-14, 0.0),
    24: (0.0, -1.65733e-05, -3.55878e-08, 4.00937e-11, -2.16945e-13, 5.66e-16),
    33: (0.0, -5.33034e-07, 2.61538e-08, -4.73509e-11, 7.83891e-14, 0.0),
    34: (0.0, -7.29151e-06, -3.35628e-09, -1.21899e-10, 9.39006e-14, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d19, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.668, 2.0, (1.8081, 22.8)),  # 1
        (73.194, 7.44, (1.72916, 54.7)),
        (296.797, 0.15, None),
        (66.234, 6.59, (1.755, 52.3)),
        (210.185, d5, None),  # 5
        (186.43, 1.4, (1.854, 40.4)),
        (18.449, 9.3, None),
        (-51.191, 0.9, (1.76385, 48.5)),
        (24.866, 6.16, (2.00069, 25.5)),
        (-109.687, d10, None),  # 10
        (-28.576, 1.2, (1.76902, 49.3)),
        (-79.826, d12, None),
        (66.184, 3.43, (1.6968, 55.5)),
        (-139.17, 1.0, None),
        (0.0, 1.0, None),  # 15: stop
        (48.113, 4.13, (1.95375, 32.3)),
        (-206.077, 1.74, None),
        (-50.948, 1.2, (2.00069, 25.5)),
        (152.066, d19, None),
        (165.603, 5.57, (1.43875, 94.7)),  # 20
        (-38.187, 0.15, None),
        (22.759, 7.9, (1.59522, 67.7)),
        (-189.209, 0.15, None),
        (36.645, 1.4, (1.88202, 37.2)),
        (14.74, 4.6, (1.497, 81.5)),  # 25
        (32.873, 1.21, None),
        (29.026, 1.0, (1.883, 40.8)),
        (21.879, 3.2, None),
        (-139.668, 1.0, (1.95375, 32.3)),
        (69.84, 0.15, None),  # 30
        (38.242, 2.58, (1.8081, 22.8)),
        (159.399, 1.0, None),
        (108.027, 7.17, (1.4971, 81.6)),
        (-24.165, 0.2, None),
        (-34.666, 1.2, (2.00069, 25.5)),  # 35
        (80.325, 5.69, (1.84666, 23.8)),
        (-38.384, 3.75, None),
        (-18.705, 1.0, (1.7725, 49.6)),
        (-41.488, 0.15, None),
        (506.172, 3.02, (2.0509, 26.9)),  # 40
        (-127.955, d41, None),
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
