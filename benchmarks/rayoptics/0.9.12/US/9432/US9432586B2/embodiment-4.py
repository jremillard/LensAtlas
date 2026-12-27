"""US9432586B2/embodiment-4: zoom lens, 9 elements, 14.489 to 40.534 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4894, 3.6403, 40.077, 22.7454, 1.7859, 7.2752, 14.200552),
    2: (24.2343, 5.40923, None, 8.8881, 4.6095, 12.6983, 14.194613),
    3: (40.5337, 5.8248, None, 0.5, 8.4459, 21.3805, 14.19634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-15.9426, -2.69407e-05, 8.12089e-07, -6.33455e-09, 8.09932e-12),
    4: (-3.0, -3.56912e-05, 7.52623e-07, -8.64942e-09, 3.97406e-12),
    7: (-0.13193, -2.0856e-05, 1.86694e-07, -1.7262e-08, 0.0),
    8: (2.56731, 2.16376e-05, -5.64323e-08, -1.60379e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.8721, 0.8, (1.8061, 40.7)),  # 1
        (11.5614, 3.7371, None),
        (61.3516, 1.4, (1.5436, 56)),
        (22.2829, 1.3774, None),
        (19.9812, 1.9699, (1.84666, 23.8)),  # 5
        (43.8218, d6, None),
        (14.5889, 3.0543, (1.80755, 40.9)),
        (-62.1798, 1.7654, None),
        (0.0, 2.0464, None),  # 9: stop
        (-26.7639, 0.5, (1.8061, 33.3)),  # 10
        (9.6066, 3.1505, (1.48749, 70.4)),
        (-12.9934, 1.0, None),
        (31.03, 1.5, (1.68223, 49.7)),
        (-311.9428, d14, None),
        (-45.8668, 0.6, (1.6355, 23.9)),  # 15
        (16.9742, d16, None),
        (45.4424, 3.2677, (1.82692, 23.3)),
        (-84.9412, d18, None),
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
