"""US8456750B2/example-4: zoom lens, 5 elements, 4.066 to 16.424 mm, f/3.04 to 6.91. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (4.066, 3.04, 40.01, 10.427, 3.343, 2.589),
    2: (8.172, 4.33, 22.17, 3.733, 7.784, 2.667),
    3: (16.424, 6.91, 11.19, 0.402, 16.859, 2.826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.0878e-03, 1.1513e-05, -4.1891e-06, 5.2157e-08),
    6: (0.344, -2.6647e-03, -1.0021e-04, -1.6362e-05, 1e-15),
    7: (-10.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.506, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 4.3501e-04, -5.2703e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-50.0, 0.7, (1.741, 52.7)),  # 1
        (4.4218, 1.35, None),
        (12.9385, 1.6, (1.632, 23)),
        (-89.3093, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (3.8098, 1.6, (1.59252, 67.9)),
        (-10.9002, 0.1, None),
        (9.2735, 1.2, (1.632, 23)),
        (3.1427, d9, None),
        (-109.329, 1.55, (1.5311, 56)),  # 10
        (-8.8801, d11, None),
        (0.0, 0.8, (1.5168, 63.9)),
        (0.0, 0.84, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
