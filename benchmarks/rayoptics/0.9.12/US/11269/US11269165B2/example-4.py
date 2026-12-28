"""US11269165B2/example-4: zoom lens, 16 elements, 24.72 to 82.45 mm, f/3.53 to 5.88. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d24, d30
    1: (24.72, 3.53, 38.53, 0.7, 18.27, 0.8, 14.16),
    2: (47.47, 4.79, 24.5, 12.43, 7.26, 3.83, 25.46),
    3: (82.45, 5.88, 14.7, 29.49, 1.8, 11.12, 32.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -4.15939e-05, -7.39851e-08, -6.80207e-10, 2.30836e-11, -1.37492e-13),
    23: (0.0, -2.36326e-04, 9.85518e-07, -3.06037e-09, -5.9574e-11, -5.35489e-14),
    24: (0.0, -2.05968e-04, 1.36386e-06, -7.52157e-09, 6.50764e-13, 7.19143e-14),
}  # fmt: skip


def rows(d2, d9, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.474, 5.85, (1.497, 81.5)),  # 1
        (-681.696, d2, None),
        (41.73, 1.1, (2.0509, 26.9)),
        (16.292, 8.08, None),
        (-42.296, 0.9, (1.59522, 67.7)),  # 5
        (18.502, 5.72, (1.85478, 24.8)),
        (-73.854, 1.74, None),
        (-26.626, 1.0, (2.0509, 26.9)),
        (-48.961, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (27.935, 2.2, (1.72916, 54.7)),
        (87061.983, 1.42, None),
        (-24.946, 0.7, (1.70154, 41.2)),
        (-48.103, 3.3, None),
        (20.111, 0.7, (1.834, 37.2)),  # 15
        (14.032, 4.79, (1.53775, 74.7)),
        (-54.203, 6.06, None),
        (50.009, 4.7, (1.61881, 63.9)),
        (-17.299, 0.8, (2.0509, 26.9)),
        (-25.498, 2.5, None),  # 20
        (-94.397, 0.7, (1.90525, 35)),
        (29.85, 4.79, None),
        (-44.85, 1.8, (1.85135, 40.1)),
        (-10849.867, d24, None),
        (83.939, 2.03, (1.84666, 23.8)),  # 25
        (9244.03, 0.15, None),
        (130.012, 2.94, (1.84666, 23.8)),
        (-82.622, 1.5, None),
        (-37.135, 1.6, (1.60311, 60.6)),
        (461.088, d30, None),  # 30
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
