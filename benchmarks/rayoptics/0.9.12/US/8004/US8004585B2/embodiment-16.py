"""US8004585B2/embodiment-16: zoom lens, 17 elements, 12.361 to 58.018 mm, f/3.51 to 5.78.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d20, d28
    1: (12.3606, 3.51495, 44.6324, 0.2654, 12.2765, 2.472, 5.1115, 14.96775),
    2: (26.7881, 4.68243, None, 12.349, 5.4088, 3.1413, 1.784, 26.135931),
    3: (58.0176, 5.78475, None, 24.4182, 1.3371, 3.1493, 1.0894, 39.067531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-0.291122, -4.87111e-05, 3.58272e-07, -3.9897e-08, 8.17183e-10, -7.54821e-12),
    14: (0.0, 1.14498e-04, -5.87437e-06, 5.18078e-07, -5.23207e-09, 0.0),
    15: (0.0, 1.17386e-04, -4.48009e-06, 4.23034e-07, -2.80694e-09, 0.0),
    21: (-0.126649, -4.33738e-05, 2.51212e-06, -1.02847e-07, 2.39403e-09, -1.16446e-11),
    22: (-0.478064, 4.82511e-06, 2.51419e-06, -9.22663e-08, 1.63502e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (41.5834, 3.9083, (1.62299, 58.1)),
        (144.8492, 0.1, None),
        (37.0661, 3.9265, (1.72916, 54.7)),
        (141.9065, d5, None),  # 5
        (33.7587, 0.7, (1.883, 40.8)),
        (8.4683, 5.1985, None),
        (-20.5563, 0.6, (1.72916, 54.7)),
        (13.2252, 0.01, (1.56732, 42.8)),
        (13.2252, 1.4702, (1.94595, 18)),  # 10
        (21.7316, 0.1, None),
        (13.4908, 1.9459, (1.684, 31.3)),
        (60.4879, d13, None),
        (46.4379, 1.5753, (1.68863, 52.8)),
        (-30.2808, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (11.0799, 4.9353, (1.6173, 50.7)),
        (-19.3576, 0.01, (1.56732, 42.8)),
        (-19.3576, 0.6, (1.8061, 33.3)),
        (12.2742, d20, None),  # 20
        (15.1712, 4.1175, (1.6082, 57.8)),
        (-15.6891, 0.1, None),
        (-101.9933, 3.8136, (1.48749, 70.4)),
        (-8.9516, 0.01, (1.56732, 42.8)),
        (-8.9516, 0.7, (1.8061, 33.3)),  # 25
        (19.6182, 2.7237, None),
        (34.1, 2.8745, (1.84666, 23.8)),
        (-50.8828, d28, None),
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
