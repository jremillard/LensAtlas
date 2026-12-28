"""US8908284B2/embodiment-6: zoom lens, 13 elements, 18.5 to 50.1 mm, f/3.6 to 5.88. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13, d19, d25, d29
    1: (18.5, 3.6, 36.44, 0.6, 12.77, 4.75, 1.37, 2.5, 11.63, 0.493504),
    2: (34.43, 4.77, 21.64, 8.76, 4.43, 5.72, 0.4, 2.5, 22.68, 0.504704),
    3: (50.1, 5.88, 15.25, 12.91, 0.6, 6.3, 0.15, 2.17, 33.72, 0.501816),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.0000424489, -1.19387e-05, 1.29199e-08, -3.04608e-10, -7.90463e-12, 0.0),
    18: (-3.61129, -1.06487e-04, -6.11011e-06, -8.02222e-08, -1.71559e-09, 6.43346e-11),
    19: (-3.06807, 1.39684e-04, -5.13683e-06, -1.03318e-07, 2.01327e-09, -1.17453e-12),
    23: (2.66621, -2.46434e-05, -7.14075e-08, 1.40114e-09, -4.63147e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d19, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.19, 1.7, (1.92286, 18.9)),  # 1
        (40.237, 4.75, (1.7725, 49.6)),
        (573.674, d3, None),
        (45.473, 1.2, (1.85135, 40.1)),
        (10.869, 7.3, None),  # 5
        (-24.954, 1.0, (1.7725, 49.6)),
        (-226.662, 0.15, None),
        (32.276, 2.2, (1.92286, 18.9)),
        (305.369, d9, None),
        (20.159, 1.9, (1.7725, 49.6)),  # 10
        (-1578.072, d11, None),
        (-21.285, 0.55, (1.83481, 42.7)),
        (39.963, d13, None),
        (13.443, 3.5, (1.72916, 54.7)),
        (-14.797, 0.8, (1.80809, 22.8)),  # 15
        (-27.609, 0.8, None),
        (0.0, 2.0, None),  # 17: stop
        (21.4, 1.85, (1.58313, 59.4)),
        (40.298, d19, None),
        (-154.216, 0.6, (1.90366, 31.3)),  # 20
        (25.487, 6.67, None),
        (26.255, 2.0, (1.52996, 55.8)),
        (33.979, 1.2, None),
        (137.466, 1.4, (1.80518, 25.4)),
        (-190.013, d25, None),  # 25
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d29, None),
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
