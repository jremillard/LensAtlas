"""US11635602B2/table-1: zoom lens, 16 elements, 15.45 to 33.95 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d11, d15, d20, d29
    1: (15.45, 4.12, 54.47, 26.41, 6.74, 1.24, 10.98, 14.8),
    2: (24.0, 4.12, 42.03, 10.39, 6.74, 6.84, 5.38, 23.82),
    3: (33.95, 4.12, 32.51, 2.7, 6.05, 10.82, 1.4, 35.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.83855e-05, -5.013e-08, 7.96652e-11, -6.23025e-14, 1.88081e-17, 8.47333e-22),
    2: (-1.0, 1.58736e-05, 4.3253e-09, 5.00119e-10, -6.12663e-12, 2.22194e-14, -2.94801e-17),
    3: (0.0, -2.02409e-05, 2.21527e-07, -1.14895e-09, 2.87698e-12, -2.8004e-15, 0.0),
    4: (0.0, -9.2868e-06, 1.89232e-07, -9.19105e-10, 2.32146e-12, -1.67719e-15, 0.0),
    26: (0.0, -1.12632e-04, 1.8608e-07, 9.66878e-10, -1.64761e-12, 0.0, 0.0),
    27: (0.0, -8.5241e-05, 2.88773e-07, 4.6457e-10, -1.74093e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d11, d15, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9923.241, 2.7, (1.58313, 59.4)),  # 1
        (14.703, 10.6, None),
        (899.997, 1.9, (1.854, 40.4)),
        (122.957, 3.65, None),
        (-61.732, 1.6, (1.59522, 67.7)),  # 5
        (26.366, 0.95, None),
        (28.73, 6.4, (1.738, 32.3)),
        (-208.248, d8, None),
        (30.242, 0.9, (2.0509, 26.9)),
        (20.499, 4.5, (1.57501, 41.5)),  # 10
        (-147.123, d11, None),
        (0.0, 2.15, None),  # 12: stop
        (21.839, 1.0, (2.00069, 25.5)),
        (15.836, 6.1, (1.497, 81.5)),
        (-108.465, d15, None),  # 15
        (-71.432, 0.85, (2.0509, 26.9)),
        (42.033, 0.4, None),
        (38.196, 5.2, (1.84666, 23.8)),
        (-17.398, 0.85, (1.8061, 33.3)),
        (266.087, d20, None),  # 20
        (24.975, 8.3, (1.43875, 94.7)),
        (-35.552, 0.15, None),
        (40.988, 9.5, (1.497, 81.5)),
        (-18.411, 1.2, (1.883, 40.8)),
        (66.884, 3.2, None),  # 25
        (-156.589, 1.8, (1.854, 40.4)),
        (377.843, 3.8, None),
        (75.939, 4.2, (1.5927, 35.3)),
        (-207.444, d29, None),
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
