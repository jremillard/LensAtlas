"""US8446520B2/embodiment-7: zoom lens, 10 elements, 5.269 to 12.37 mm, f/2.07 to 2.77. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2691, 2.07001, 45.5749, 23.3636, 5.0995, 4.2965, 4.0744, 0.878004),
    2: (8.0454, 2.3545, None, 9.7995, 4.5171, 5.2005, 5.5359, 0.878432),
    3: (12.3704, 2.77182, None, 1.5, 3.0, 6.5542, 7.9162, 0.873532),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.85142, 3.9691e-04, -1.32061e-06, 1.62746e-08, -4.52082e-11, 2.52047e-26),
    5: (3.92686, -2.2084e-04, -6.53734e-06, 1.49216e-07, -7.69756e-09, -7.32507e-28),
    10: (-0.106936, -2.1374e-04, 5.10378e-06, -5.19377e-07, 1.61556e-08, 0.0),
    17: (0.0, 3.22743e-05, 5.56174e-06, -9.74806e-07, 6.08346e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.156, 1.85, (1.74993, 45.4)),  # 1
        (7.58, 3.853, None),
        (12.455, 2.1, (1.92286, 20.9)),
        (17.841, d4, None),
        (13.348, 2.255, (1.80359, 40.8)),  # 5
        (-18.646, 0.005, (1.56732, 42.8)),
        (-18.646, 0.5, (1.8061, 33.3)),
        (16.85, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.889, 3.0, (1.68863, 52.8)),  # 10
        (-48.295, 0.582, None),
        (11.196, 1.713, (1.83481, 42.7)),
        (-12.55, 0.005, (1.56732, 42.8)),
        (-12.55, 0.439, (1.71736, 29.5)),
        (5.796, d15, None),  # 15
        (15.383, 1.364, (1.60602, 57.4)),
        (-289.018, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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
