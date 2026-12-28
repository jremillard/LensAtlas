"""US11921268B2/example-7: zoom lens, 25 elements, 20.7 to 49 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d17, d25, d28, d29, d34, d45
    1: (20.7, 2.22, 46.27, 1.0, 1.0, 19.37, 4.82, 7.5, 30.68, 39.0),
    2: (30.67, 2.22, 35.2, 6.0, 22.31, 5.44, 8.93, 2.04, 18.14, 40.5),
    3: (49.0, 2.22, 23.82, 11.0, 43.62, 2.94, 1.62, 1.17, 1.01, 42.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.07773e-06, -1.09011e-09, 5.81164e-13, -1.96448e-16, 2.87217e-20),
    9: (0.0, -1.52208e-06, 3.6676e-10, -1.39217e-13, 3.64352e-17, 0.0),
    17: (0.0, 2.22472e-07, 3.95687e-11, -1.83418e-14, 2.25726e-17, 0.0),
    30: (0.0, -1.20352e-06, 2.95319e-10, -1.11556e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d17, d25, d28, d29, d34, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (226.584, 2.8, (1.83481, 42.7)),  # 1
        (36.972, 12.49, None),
        (86.714, 2.0, (1.8919, 37.1)),
        (49.097, 17.47, None),
        (-64.883, 1.7, (1.56384, 60.7)),  # 5
        (215.292, 2.8, None),
        (148.55, 8.19, (1.85478, 24.8)),
        (-207.952, 2.5, None),
        (89.351, 11.9, (1.53775, 74.7)),
        (-139.423, 4.64, None),  # 10
        (181.617, 2.0, (1.85478, 24.8)),
        (59.97, 15.26, (1.43875, 94.7)),
        (-136.573, 0.2, None),
        (501.211, 6.32, (1.6398, 34.5)),
        (-425.241, d15, None),  # 15
        (1433.812, 9.39, (1.43875, 94.7)),
        (-65.281, d17, None),
        (146.883, 1.2, (1.6968, 55.5)),
        (33.685, 7.22, None),
        (-79.281, 1.0, (1.43875, 94.7)),  # 20
        (65.218, 0.2, None),
        (48.618, 4.78, (1.7888, 28.4)),
        (-13420.611, 4.11, None),
        (-50.361, 1.1, (1.9165, 31.6)),
        (-87.759, d25, None),  # 25
        (-104.734, 1.1, (1.6968, 55.5)),
        (132.388, 1.95, (2.00069, 25.5)),
        (197.912, d28, None),
        (0.0, d29, None),  # 29: stop
        (73.202, 6.93, (1.83481, 42.7)),  # 30
        (-78.43, 0.2, None),
        (-521.807, 6.47, (1.68893, 31.1)),
        (-41.212, 1.1, (2.001, 29.1)),
        (-677.782, d34, None),
        (38.882, 8.55, (1.497, 81.5)),  # 35
        (3136.536, 0.2, None),
        (53.839, 1.1, (2.001, 29.1)),
        (24.976, 11.09, (1.53775, 74.7)),
        (-469.207, 0.1, None),
        (46.797, 8.63, (1.92286, 18.9)),  # 40
        (-55.054, 1.1, (1.85478, 24.8)),
        (29.928, 7.04, None),
        (110.579, 8.11, (1.43875, 94.7)),
        (-25.875, 1.1, (2.00069, 25.5)),
        (-56.066, d45, None),  # 45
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
