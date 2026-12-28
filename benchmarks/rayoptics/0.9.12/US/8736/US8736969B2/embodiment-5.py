"""US8736969B2/embodiment-5: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23, d27
    1: (8.0, 1.9, 34.51, 0.82, 47.34, 5.29, 0.84),
    2: (136.0, 2.44, 2.32, 39.69, 2.0, 1.75, 10.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (216.896, 1.32449e-05, -3.50256e-08, 1.29011e-10, -3.7691e-13),
}  # fmt: skip


def rows(d11, d20, d23, d27):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-160.741, 2.2, (1.801, 35)),  # 1
        (1575.477, 4.57, None),
        (391.677, 2.2, (1.84666, 23.8)),
        (86.467, 14.1, (1.43875, 94.9)),
        (-166.243, 0.5, None),  # 5
        (225.272, 7.29, (1.43387, 95.1)),
        (-250.453, 5.11, None),
        (94.264, 9.24, (1.72916, 54.7)),
        (-448.372, 0.15, None),
        (53.318, 5.56, (1.788, 47.4)),  # 10
        (101.757, d11, None),
        (239.088, 1.0, (1.83481, 42.7)),
        (14.185, 5.69, None),
        (-292.596, 6.33, (1.80809, 22.8)),
        (-14.548, 0.75, (1.83481, 42.7)),  # 15
        (29.97, 0.66, None),
        (21.967, 5.12, (1.60342, 38)),
        (-32.149, 1.0, None),
        (-20.438, 0.75, (1.83481, 42.7)),
        (-66.458, d20, None),  # 20
        (-24.262, 0.75, (1.755, 52.3)),
        (40.422, 3.23, (1.84666, 23.8)),
        (-370.179, d23, None),
        (-70.801, 3.47, (1.67003, 47.2)),
        (-25.703, 0.2, None),  # 25
        (44.707, 3.9, (1.48749, 70.2)),
        (-154.148, d27, None),
        (0.0, 1.34, None),  # 28: stop
        (90.425, 5.79, (1.50127, 56.5)),
        (-32.267, 1.2, (1.883, 40.8)),  # 30
        (-471.83, 33.0, None),
        (64.432, 5.22, (1.497, 81.5)),
        (-43.149, 0.5, None),
        (-138.707, 1.4, (1.834, 37.2)),
        (27.24, 5.2, (1.48749, 70.2)),  # 35
        (-366.027, 2.12, None),
        (50.056, 7.49, (1.50127, 56.5)),
        (-25.415, 1.4, (1.883, 40.8)),
        (-120.075, 1.32, None),
        (48.467, 4.97, (1.51742, 52.4)),  # 40
        (-59.348, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 6.89, None),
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
