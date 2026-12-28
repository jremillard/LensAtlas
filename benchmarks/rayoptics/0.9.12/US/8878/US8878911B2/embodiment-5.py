"""US8878911B2/embodiment-5: zoom lens, 22 elements, 8 to 32 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d21, d29, d32, d50
    1: (8.0, 2.8, 34.51, 1.44, 27.96, 1.4, 5.011697),
    2: (16.0, 2.79, 18.97, 16.69, 9.12, 5.0, 4.992716),
    3: (24.0, 2.8, 12.91, 23.11, 3.47, 4.22, 4.994614),
    4: (28.0, 2.8, 11.11, 25.16, 2.62, 3.03, 4.986164),
    5: (32.0, 2.8, 9.75, 26.76, 2.49, 1.55, 4.993155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (207727.0, 2.06905e-06, -2.27067e-09, 2.27155e-12, -1.30652e-15, 8.21057e-20),
    12: (351.086, 6.87077e-07, -7.5188e-10, 4.94899e-12, -2.21454e-14, 4.20792e-17),
}  # fmt: skip


def rows(d21, d29, d32, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11636.568, 1.8, (1.883, 40.8)),  # 1
        (38.273, 10.91, None),
        (-65.755, 1.5, (1.83481, 42.7)),
        (-1884.793, 0.15, None),
        (82.355, 5.53, (1.92286, 18.9)),  # 5
        (-477.686, 3.0, None),
        (0.0, 7.0, (1.51633, 64.1)),
        (0.0, 3.0, None),
        (0.0, 60.0, (1.83481, 42.7)),
        (0.0, 3.0, None),  # 10
        (132.422, 3.32, (1.60311, 60.6)),
        (-531.4, 3.0, None),
        (0.0, 40.0, (1.83481, 42.7)),
        (0.0, 3.0, None),
        (343.593, 1.2, (2.0033, 28.3)),  # 15
        (57.266, 4.73, (1.497, 81.5)),
        (-94.441, 0.15, None),
        (320.636, 3.07, (1.5924, 68.3)),
        (-84.873, 0.15, None),
        (31.496, 3.43, (1.6968, 55.5)),  # 20
        (70.898, d21, None),
        (78.869, 0.7, (2.0033, 28.3)),
        (17.703, 2.34, None),
        (-28.524, 0.7, (1.816, 46.6)),
        (95.138, 4.64, None),  # 25
        (53.288, 4.33, (1.80518, 25.4)),
        (-25.852, 0.27, None),
        (-23.431, 0.7, (1.7725, 49.6)),
        (-238.501, d29, None),
        (-35.516, 0.7, (1.72916, 54.7)),  # 30
        (225.645, 2.5, (1.80809, 22.8)),
        (-140.549, d32, None),
        (0.0, 1.7, None),  # 33: stop
        (52.499, 4.84, (1.58913, 61.1)),
        (-43.136, 0.15, None),  # 35
        (99.064, 0.7, (1.83481, 42.7)),
        (19.598, 5.42, (1.50137, 56.4)),
        (-112.286, 4.87, None),
        (32.056, 5.35, (1.51633, 64.1)),
        (-38.827, 0.7, (1.883, 40.8)),  # 40
        (194.53, 0.4, None),
        (21.854, 3.43, (1.58913, 61.1)),
        (52.624, 16.96, None),
        (21.154, 0.7, (1.90366, 31.3)),
        (13.946, 4.34, None),  # 45
        (29.975, 2.7, (1.50127, 56.5)),
        (-79.348, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, d50, None),  # 50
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
