"""US8665531B2/example-2: zoom lens, 19 elements, 72.49 to 200.68 mm, f/4.63 to 5.42. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d19, d26, d31
    1: (72.49, 4.63, 16.62, 3.54, 8.72, 3.09, 9.08, 12.7, 2.47),
    2: (135.49, 4.85, 9.07, 33.2, 3.8, 12.27, 4.82, 11.59, 3.58),
    3: (290.86, 5.85, 4.25, 60.03, 0.74, 18.93, 1.22, 1.13, 14.04),
    4: (100.36, 4.63, 12.16, 20.74, 6.4, 7.71, 6.78, 12.45, 2.73),
    5: (200.68, 5.42, 6.15, 47.76, 1.94, 16.67, 2.29, 7.97, 7.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 1.64081e-06, -4.9894e-09, -1.1979e-13),
}  # fmt: skip


def rows(d7, d12, d16, d19, d26, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.85, None),  # 1
        (70.515, 2.2, (1.84666, 23.8)),
        (49.931, 0.8, (1.76498, 15)),
        (52.204, 10.0, (1.497, 81.6)),
        (-1398.871, 0.15, None),  # 5
        (94.712, 3.77, (1.51823, 59)),
        (207.983, d7, None),
        (-808.04, 1.1, (1.85026, 32.3)),
        (59.335, 2.02, None),
        (-51.523, 0.9, (1.804, 46.6)),  # 10
        (25.952, 3.19, (1.84666, 23.9)),
        (916.257, d12, None),
        (31.224, 1.3, (1.80518, 25.4)),
        (19.887, 5.87, (1.58313, 59.4)),
        (-66.502, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-23.065, 1.9, (1.58913, 61.1)),
        (32.834, 2.56, (1.80518, 25.4)),
        (120.624, d19, None),
        (-396.032, 3.83, (1.58313, 59.4)),  # 20
        (-25.98, 0.15, None),
        (86.853, 5.16, (1.48749, 70.2)),
        (-23.136, 1.0, (1.84666, 23.9)),
        (-58.442, 0.15, None),
        (34.725, 3.64, (1.56384, 60.7)),  # 25
        (-358.624, d26, None),
        (-183.421, 1.1, (1.83481, 42.7)),
        (31.077, 1.43, None),
        (79.321, 4.38, (1.80518, 25.4)),
        (-27.814, 1.1, (1.83481, 42.7)),  # 30
        (47.494, d31, None),
        (38.31, 3.53, (1.51742, 52.4)),
        (67.143, 40.5, None),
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
