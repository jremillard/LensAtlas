"""US7969661B2/example-2: zoom lens, 10 elements, 14.24 to 41.25 mm, f/3.64 to 5.77. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d17
    1: (14.24, 3.64, 41.6, 32.663, 12.807),
    2: (24.42, 4.49, None, 13.035, 24.506),
    3: (41.25, 5.77, None, 1.832, 43.973),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4661, -1.1971e-05, -8.1617e-08, 2.2803e-10, -1.8905e-12),
    18: (-6.7655, 6.2372e-05, 2.9966e-07, -1.9333e-09, 0.0),
    19: (-4.9999, 8.7669e-05, 3.2082e-07, -1.5923e-09, -6.2892e-13),
}  # fmt: skip


def rows(d7, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.182, 1.95, (1.7725, 49.6)),  # 1
        (14.997, 0.2, (1.5194, 51.94)),
        (12.346, 6.068, None),
        (63.423, 1.5, (1.6968, 55.53)),
        (36.384, 1.051, None),  # 5
        (22.408, 3.147, (1.84666, 23.78)),
        (40.445, d7, None),
        (22.598, 2.635, (1.83481, 42.71)),
        (0.0, 3.257, None),
        (0.0, 0.9, None),  # 10: stop
        (18.271, 4.3, (1.497, 81.54)),
        (-20.672, 1.147, (1.90366, 31.32)),
        (18.683, 4.903, None),
        (253.605, 1.966, (1.6968, 55.53)),
        (-32.861, 0.199, None),  # 15
        (150.067, 2.122, (1.58144, 40.75)),
        (-51.731, d17, None),
        (-28.645, 2.2, (1.52542, 55.78)),
        (-26.458, 11.3, None),
        (0.0, 4.082, (1.51633, 64.14)),  # 20
        (0.0, 0.745, None),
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
    # From surface 19, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
