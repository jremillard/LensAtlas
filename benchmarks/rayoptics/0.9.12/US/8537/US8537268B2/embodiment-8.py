"""US8537268B2/embodiment-8: zoom lens, 10 elements, 5.271 to 12.369 mm, f/2.07 to 2.8. RayOptics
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
    1: (5.2709, 2.07058, 45.5394, 21.4345, 5.9883, 4.3396, 3.5408, 0.880999),
    2: (8.0455, 2.37355, None, 9.0602, 4.8062, 5.3349, 5.0839, 0.879407),
    3: (12.3689, 2.80491, None, 1.5, 3.0, 6.7548, 7.6512, 0.868375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.53987, 6.02864e-04, -4.74973e-06, 5.1342e-08, -2.16011e-10, 2.55461e-29),
    5: (4.23399, -2.05015e-04, -6.25457e-06, 1.54072e-07, -7.2702e-09, 0.0),
    10: (-0.0388628, -2.24844e-04, 7.45501e-06, -7.339e-07, 2.23128e-08, 0.0),
    17: (0.0, 2.15833e-05, 1.28143e-05, -1.52561e-06, 7.60102e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.722, 1.85, (1.74993, 45.4)),  # 1
        (7.494, 3.546, None),
        (12.261, 2.1, (1.92286, 20.9)),
        (17.262, d4, None),
        (13.879, 2.2, (1.80359, 40.8)),  # 5
        (-25.952, 0.005, (1.56732, 42.8)),
        (-25.952, 0.57, (1.8061, 33.3)),
        (19.006, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (9.985, 2.65, (1.68863, 52.8)),  # 10
        (-75.404, 0.784, None),
        (10.972, 1.621, (1.83481, 42.7)),
        (-15.553, 0.005, (1.56732, 42.8)),
        (-15.553, 0.405, (1.72825, 28.3)),
        (5.717, d15, None),  # 15
        (12.483, 2.024, (1.60602, 57.4)),
        (178.731, d17, None),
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
