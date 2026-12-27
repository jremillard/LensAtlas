"""US8004585B2/embodiment-10: zoom lens, 15 elements, 14.4 to 43.971 mm, f/3.61 to 5.34. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4, 3.60857, 40.4086, 0.5, 3.4709, 11.8734, 20.865127),
    2: (25.1644, 4.53853, None, 9.2699, 2.7585, 6.559, 28.174066),
    3: (43.971, 5.34109, None, 18.8608, 3.8709, 2.6, 36.354787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (2.89522, -1.2855e-04, -1.62009e-07, -5.76957e-09, 2.5561e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.7502, 1.2, (1.84666, 23.8)),  # 1
        (23.3165, 0.01, (1.56732, 42.8)),
        (23.3165, 7.5379, (1.8042, 46.5)),
        (167.7501, d4, None),
        (42.9151, 0.7, (1.883, 40.8)),  # 5
        (9.0375, 4.4998, None),
        (-75.2354, 0.7, (1.8042, 46.5)),
        (22.0197, 0.15, None),
        (14.9686, 3.063, (1.84666, 23.8)),
        (-72.1031, d10, None),  # 10
        (-19.9718, 0.8, (1.8042, 46.5)),
        (-130.6187, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (-106.1096, 1.3496, (1.8042, 46.5)),
        (-42.0118, 0.15, None),  # 15
        (14.2324, 3.0212, (1.73636, 53.7)),
        (-15.8985, 0.01, (1.56732, 42.8)),
        (-15.8985, 0.8637, (1.82815, 30)),
        (140.7742, 6.4549, None),
        (50.6385, 0.8, (1.62041, 60.3)),  # 20
        (25.6381, 2.1144, None),
        (16.8812, 4.9527, (1.51443, 63.3)),
        (-8.036, 0.01, (1.56732, 42.8)),
        (-8.036, 0.8, (1.77823, 48.9)),
        (-32.9473, d25, None),  # 25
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
