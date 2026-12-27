"""US8000025B2/table-23: zoom lens, 13 elements, 4.65 to 52.085 mm, f/3.4 to 5.85. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (4.6499, 3.40109, 40.6107, 0.3, 18.9756, 4.6225, 3.0528, 0.960643),
    2: (14.9976, 4.57355, None, 9.4768, 6.8855, 4.0673, 8.5565, 0.944388),
    3: (52.0854, 5.84643, None, 18.9347, 1.0, 13.9922, 4.473, 0.870387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.44859e-06, -3.16138e-09, -4.46348e-11, 1.30269e-13),
    10: (0.0, -1.36503e-04, -7.12314e-07, -3.65563e-08, -2.35003e-09),
    14: (-1.18891, -7.28073e-04, -9.31333e-05, 7.94547e-07, -7.01384e-07),
    20: (0.0, -1.01241e-04, 7.25117e-06, -1.67079e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.9829, 0.75, (1.80518, 25.5)),  # 1
        (13.8878, 0.01, (1.56732, 42.8)),
        (13.8878, 4.375, (1.6655, 55.3)),
        (0.0, d4, None),
        (84.912, 0.4, (1.90366, 31.3)),  # 5
        (5.3932, 3.2405, None),
        (-28.2219, 0.4, (1.62299, 58.1)),
        (9.7974, 0.01, (1.56732, 42.8)),
        (9.7974, 2.1511, (2.0017, 20.6)),
        (98.54, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (4.6032, 2.5082, (1.48749, 70.4)),
        (-27.4769, 0.2, None),
        (6.6056, 1.7401, (1.68398, 31.2)),
        (-15.5615, 0.01, (1.56732, 42.8)),  # 15
        (-15.5615, 0.4, (2.00069, 25.5)),
        (4.8408, 0.4, None),
        (33.5738, 0.8, (1.62004, 36.3)),
        (-45.8796, d19, None),
        (10.44, 1.3051, (1.51443, 63.6)),  # 20
        (19.7182, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
