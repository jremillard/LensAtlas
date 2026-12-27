"""US8908283B2/example-9: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d21
    1: (18.5, 3.7, 39.0, 33.78, 2.43, 16.35, 38.516392),
    2: (35.2, 5.0, None, 11.13, 7.79, 10.99, 54.605575),
    3: (53.4, 5.9, None, 3.66, 12.02, 6.76, 72.672049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4722e-05, 7.9219e-08, -1.4112e-10, 8.5922e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.5277, 1.9, (1.5168, 64.1)),  # 1
        (15.4284, 0.17, (1.55389, 38.1)),
        (13.345, 10.0, None),
        (-203.2133, 1.5, (1.62299, 58.2)),
        (70.4202, 1.1, None),  # 5
        (27.2078, 3.1, (2.14352, 17.8)),
        (33.038, d7, None),
        (34.2985, 0.9, (1.84666, 23.8)),
        (17.981, 4.2, (1.51823, 58.9)),
        (-30.6254, 0.1, None),  # 10
        (19.4154, 1.9, (1.51823, 58.9)),
        (38.9724, d12, None),
        (0.0, 2.9, None),  # 13: stop
        (-37.8261, 2.75, (1.85026, 32.4)),
        (-10.7739, 0.8, (1.804, 46.6)),  # 15
        (86.6088, d16, None),
        (0.0, 3.2, (1.51823, 58.9)),
        (-25.3312, 0.1, None),
        (140.4429, 5.2, (1.48749, 70.5)),
        (-16.6752, 1.3, (1.85026, 32.4)),  # 20
        (-40.5396, d21, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
