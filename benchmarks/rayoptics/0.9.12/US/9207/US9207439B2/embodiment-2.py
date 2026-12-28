"""US9207439B2/embodiment-2: zoom lens, 24 elements, 20 to 100 mm, f/2.76 to 2.77. RayOptics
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
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d19, d21, d24
    1: (20.0, 2.76, 36.5, 0.33, 13.2, 41.89, 11.4),
    2: (69.46, 2.77, 12.03, 47.29, 9.42, 3.85, 6.26),
    3: (100.0, 2.77, 8.42, 54.93, 2.0, 7.88, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (9.4977, 1.41404e-07, -8.11081e-11, -8.91733e-14, 9.07733e-18, 1.22996e-20, -3.34625e-24, -2.85941e-27),
    7: (-10.1535, 2.41448e-08, -8.83432e-11, 9.1568e-14, 1.31238e-17, -6.30445e-20, 4.91891e-23, -1.2934e-26),
}  # fmt: skip


def rows(d15, d19, d21, d24):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (152.946, 2.7, (1.7725, 49.6)),  # 1
        (42.913, 21.97, None),
        (-290.72, 2.2, (1.6968, 55.5)),
        (198.244, 5.1, None),
        (92.19, 8.05, (1.92286, 18.9)),  # 5
        (183.852, 1.5, None),
        (129.463, 8.07, (1.60311, 60.6)),
        (-469.585, 13.91, None),
        (193.883, 1.4, (1.84666, 23.8)),
        (53.705, 13.59, (1.497, 81.5)),  # 10
        (-915.793, 0.2, None),
        (153.823, 6.07, (1.497, 81.5)),
        (-2497.182, 0.2, None),
        (179.148, 9.55, (1.7725, 49.6)),
        (-116.727, d15, None),  # 15
        (100.91, 1.2, (1.7725, 49.6)),
        (32.733, 5.88, None),
        (-70.95, 1.2, (1.72916, 54.7)),
        (68.926, d19, None),
        (99.693, 2.74, (1.71736, 29.5)),  # 20
        (-260.213, d21, None),
        (-32.225, 1.0, (1.7725, 49.6)),
        (53.944, 4.39, (1.92286, 18.9)),
        (-115.09, d24, None),
        (0.0, 1.5, None),  # 25: stop
        (476.468, 3.27, (1.7725, 49.6)),
        (-84.289, 0.15, None),
        (87.373, 3.1, (1.7725, 49.6)),
        (-1009.541, 0.15, None),
        (46.739, 6.54, (1.48749, 70.2)),  # 30
        (-57.076, 1.0, (1.84666, 23.8)),
        (55.202, 10.85, None),
        (45.838, 5.25, (1.72916, 54.7)),
        (-110.502, 0.1, None),
        (56.345, 4.64, (1.48749, 70.2)),  # 35
        (-75.036, 1.0, (1.80518, 25.4)),
        (35.746, 8.23, None),
        (41.815, 7.0, (1.80809, 22.8)),
        (-35.739, 1.0, (1.64, 60.1)),
        (28.73, 3.88, None),  # 40
        (36.58, 7.98, (1.497, 81.5)),
        (-25.203, 1.0, (2.00069, 25.5)),
        (-78.734, 50.07, None),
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
