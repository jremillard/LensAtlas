"""US8908283B2/example-5: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.8 to 6.2. RayOptics 0.9.12.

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
    1: (18.5, 3.8, 39.25, 32.3, 2.71, 16.54, 38.132532),
    2: (35.3, 5.3, None, 9.65, 8.06, 11.19, 55.126298),
    3: (53.4, 6.2, None, 2.18, 12.3, 6.96, 73.730631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.6205e-05, 5.9408e-08, -4.881e-11, 7.6103e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.5513, 1.9, (1.5168, 64.1)),  # 1
        (15.6014, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-203.6563, 1.5, (1.62299, 58.2)),
        (35.4686, 1.1, None),  # 5
        (29.5562, 3.1, (1.78472, 25.7)),
        (74.7181, d7, None),
        (59.7272, 0.9, (1.84666, 23.8)),
        (23.3566, 4.3, (1.51823, 58.9)),
        (-28.6402, 0.1, None),  # 10
        (19.3966, 1.8, (1.51823, 58.9)),
        (52.8204, d12, None),
        (0.0, 2.9, None),  # 13: stop
        (-43.5025, 2.75, (1.94595, 18)),
        (-17.9969, 0.8, (1.85, 32.4)),  # 15
        (111.8314, d16, None),
        (0.0, 3.2, (1.51742, 52.3)),
        (-23.6843, 0.1, None),
        (100.1845, 5.7, (1.497, 81.6)),
        (-16.586, 1.3, (1.85026, 32.4)),  # 20
        (-55.6622, d21, None),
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
