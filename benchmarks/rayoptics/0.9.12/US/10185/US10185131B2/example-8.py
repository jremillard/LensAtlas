"""US10185131B2/example-8: zoom lens, 8 elements, 12.85 to 49.07 mm, f/3.63 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (12.85, 3.63, 44.47, 15.59, 5.74, 1.77),
    2: (26.16, 5.0, None, 5.74, 2.59, 14.26),
    3: (49.07, 6.5, None, 0.7, 0.88, 33.17),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.06144e-04, 2.45708e-06),
    4: (0.0, -3.38458e-04, 2.53398e-06),
    7: (0.0, -4.80378e-05, -5.64884e-07),
    8: (0.225, 1.43751e-04, -2.86304e-07),
    12: (0.0, 1.03622e-04, 9.15213e-07),
    14: (0.0, 1.34838e-04, 4.46037e-08),
    15: (0.0, 2.61427e-04, 2.38873e-07),
    16: (0.0, -8.80804e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (117.05, 0.9, (1.883, 40.76)),  # 1
        (12.212, 2.4, None),
        (16.695, 0.9, (1.8061, 40.92)),
        (12.542, 0.3, None),
        (13.485, 3.37, (1.84666, 23.78)),  # 5
        (29.029, d6, None),
        (10.343, 3.57, (1.7432, 49.34)),
        (-32.075, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (-23.131, 0.75, (1.90366, 31.32)),  # 10
        (9.543, 3.44, (1.497, 81.61)),
        (-8.787, d12, None),
        (-18.853, 4.51, (1.63493, 23.9)),
        (-10.0, 2.5, None),
        (-7.428, 1.0, (1.53071, 55.69)),  # 15
        (-779.506, d16, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
