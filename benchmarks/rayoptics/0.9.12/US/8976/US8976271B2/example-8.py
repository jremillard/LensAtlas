"""US8976271B2/example-8: zoom lens, 13 elements, 4.42 to 148.25 mm, f/2.7 to 5.03. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (4.42, 2.7, 37.01, 0.92, 31.72, 12.69, 2.68, 3.22, 8.78),
    2: (12.77, 4.26, 16.88, 17.42, 17.57, 0.5, 3.23, 5.67, 15.48),
    3: (148.25, 5.03, 1.5, 62.79, 1.27, 3.21, 2.48, 24.2, 9.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.529634, -2.2601e-05, 1.07748e-07, -2.96223e-08, 7.23156e-10),
    14: (-241.36, -2.87477e-05, 3.05881e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.067, 1.8, (1.8061, 33.3)),  # 1
        (52.885, 5.03, (1.497, 81.5)),
        (-218.6, 0.18, None),
        (45.553, 3.22, (1.59282, 68.6)),
        (131.49, d5, None),  # 5
        (120.679, 0.95, (1.883, 40.8)),
        (8.615, 4.92, None),
        (-34.305, 0.7, (1.7725, 49.6)),
        (28.642, 0.2, None),
        (16.947, 2.3, (1.92286, 18.9)),  # 10
        (89.165, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.778, 4.3, (1.55332, 71.7)),
        (-74.715, 1.67, None),
        (38.527, 0.5, (1.64769, 33.8)),  # 15
        (10.092, 0.37, None),
        (13.822, 0.5, (1.804, 46.6)),
        (8.013, 2.11, (1.48749, 70.2)),
        (-31.006, d19, None),
        (-564.447, 0.7, (1.48749, 70.2)),  # 20
        (26.449, d21, None),
        (20.74, 2.25, (1.7859, 44.2)),
        (-55.591, 1.26, (1.94595, 18)),
        (-1698.441, d24, None),
        (0.0, 0.3, (1.51633, 64.1)),  # 25
        (0.0, 0.47, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.53, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
