"""US8004585B2/embodiment-5: zoom lens, 15 elements, 14.401 to 43.416 mm, f/3.62 to 5.66. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.401, 3.62104, 40.4482, 0.6229, 3.4652, 12.2873, 15.067146),
    2: (25.0043, 5.03037, None, 4.6469, 3.1732, 4.9179, 26.511874),
    3: (43.4164, 5.66149, None, 20.7822, 4.6556, 1.6, 32.518577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -6.89162e-05, -1.16507e-07, -1.02112e-08, 3.91677e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.9607, 1.2, (1.84666, 23.8)),  # 1
        (25.9206, 0.01, (1.56732, 42.8)),
        (25.9206, 6.5509, (1.8042, 46.5)),
        (169.0197, d4, None),
        (48.5182, 0.7, (1.90366, 31.3)),  # 5
        (9.2963, 4.9156, None),
        (-35.6821, 0.7, (1.8042, 46.5)),
        (24.7006, 0.2941, None),
        (18.1265, 3.4927, (1.92286, 20.9)),
        (-42.043, d10, None),  # 10
        (-24.1275, 0.7, (1.8061, 33.3)),
        (-126.4629, d12, None),
        (-199.2417, 1.4397, (1.8042, 46.5)),
        (-41.6783, 1.1, None),
        (16.185, 3.0463, (1.7859, 43.9)),  # 15
        (-15.2092, 0.01, (1.56732, 42.8)),
        (-15.2092, 0.7171, (1.84666, 23.8)),
        (190.4483, 1.1562, None),
        (0.0, 10.8149, None),  # 19: stop
        (104.9444, 3.0031, (1.51443, 63.3)),  # 20
        (-8.8827, 0.01, (1.56732, 42.8)),
        (-8.8827, 0.7, (1.8042, 46.5)),
        (-78.3191, 3.2051, None),
        (26.9178, 2.3895, (1.54814, 45.8)),
        (-500.0, d25, None),  # 25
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
