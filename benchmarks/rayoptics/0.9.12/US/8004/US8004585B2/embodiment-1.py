"""US8004585B2/embodiment-1: zoom lens, 11 elements, 14.409 to 43.968 mm, f/3.61 to 5.99. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d21
    1: (14.4088, 3.60905, 40.3126, 0.5, 4.425, 11.5485, 15.841159),
    2: (25.1686, 4.84348, None, 6.5616, 2.524, 6.6183, 25.458212),
    3: (43.9679, 5.99491, None, 14.9075, 2.998, 3.1, 36.326223),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.222931, 3.37806e-05, 7.70077e-07, -4.63479e-08, 7.39065e-10),
}  # fmt: skip


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.2171, 1.2, (1.84666, 23.8)),  # 1
        (25.4347, 5.1921, (1.8042, 46.5)),
        (981.9553, d3, None),
        (82.5904, 0.7, (1.883, 40.8)),
        (9.3802, 4.7579, None),  # 5
        (-35.7324, 0.7, (1.8042, 46.5)),
        (44.3284, 0.15, None),
        (18.9404, 3.0402, (1.84666, 23.8)),
        (-49.2105, d9, None),
        (-19.76, 0.8, (1.8042, 46.5)),  # 10
        (-138.2854, d11, None),
        (41.9176, 2.2702, (1.48749, 70.4)),
        (-18.7875, 3.0, None),
        (0.0, 0.8, None),  # 14: stop
        (11.8059, 9.5987, (1.48749, 70.4)),  # 15
        (-9.2504, 0.8, (1.80991, 41)),
        (-19.1709, 0.1, None),
        (22.7329, 0.8, (1.8433, 24.7)),
        (9.424, 8.9308, None),
        (21.0266, 2.0303, (1.7822, 25.7)),  # 20
        (41.2953, d21, None),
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
