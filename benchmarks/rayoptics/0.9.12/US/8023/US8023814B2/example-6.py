"""US8023814B2/example-6: zoom lens, 18 elements, 14.507 to 135.673 mm, f/4.02 to 6.19. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.5073, 4.01555, 41.184, 0.7206, 3.2352, 19.1231, 9.4511, 2.798904),
    2: (44.3136, 5.43865, None, 22.7129, 3.8636, 9.0032, 27.7, 2.829234),
    3: (135.673, 6.18901, None, 42.0552, 7.9752, 2.6742, 42.5015, 2.858999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-6.33103, 2.69491e-05, -3.05186e-08, -6.62321e-10, 5.86168e-12, -1.50045e-14),
    13: (0.0, -1.05961e-04, 2.73259e-06, -4.43877e-08, 4.92699e-10, -2.629e-12),
    14: (-332.156, -5.95955e-05, 2.15105e-06, -4.17605e-08, 6.02623e-10, -4.39885e-12),
    16: (0.0, -4.15119e-06, -7.97858e-09, -9.21972e-11, 2.26181e-11, -4.1025e-14),
    17: (0.0, 3.37315e-05, -1.24287e-07, 4.05692e-09, -5.92081e-11, 5.70665e-13),
    22: (0.0, 7.12658e-06, 3.1388e-07, -7.94374e-09, 8.71504e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.3888, 1.8314, (1.84666, 23.8)),  # 1
        (51.3272, 7.1716, (1.497, 81.6)),
        (-1041.5225, 0.15, None),
        (50.0833, 5.8887, (1.713, 53.9)),
        (179.317, d5, None),  # 5
        (150.2294, 0.1, (1.51358, 51.6)),
        (90.1456, 1.1, (1.883, 40.8)),
        (13.0641, 6.2144, None),
        (-20.0753, 0.8, (1.883, 40.8)),
        (-49.2449, 0.8426, None),  # 10
        (31.5625, 3.212, (1.94595, 18)),
        (-60.0718, d12, None),
        (-20.8791, 1.2, (1.7555, 45.6)),
        (104.8601, d14, None),
        (0.0, 0.8181, None),  # 15: stop
        (23.8323, 2.4835, (1.692, 50.6)),
        (-50.6912, 2.0585, None),
        (15.545, 3.2139, (1.713, 53.9)),
        (-186.0008, 0.8107, (2.00069, 25.5)),
        (15.3705, 1.5827, None),  # 20
        (32.8449, 6.2941, (1.59201, 67)),
        (-19.6369, 0.8563, None),
        (93.811, 2.9249, (1.80486, 24.7)),
        (-13.6002, 0.8152, (1.835, 42.7)),
        (16.7289, 2.5379, None),  # 25
        (23.931, 4.0132, (1.497, 81.6)),
        (-14.5818, 0.8, (1.835, 43)),
        (-54.9354, 1.2583, None),
        (-14.784, 0.8, (1.726, 53.4)),
        (-28.7417, 0.4417, None),  # 30
        (35.7631, 3.2686, (1.5168, 64.2)),
        (-65.173, d32, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d34, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
