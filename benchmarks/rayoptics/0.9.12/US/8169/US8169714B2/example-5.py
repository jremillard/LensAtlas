"""US8169714B2/example-5: zoom lens, 12 elements, 8.16 to 15.68 mm, f/4.08 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d21
    1: (8.16, 4.08, 55.95, 24.031, 17.323),
    2: (15.68, 5.77, 34.6, 1.5, 29.738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (187.82, 1.683e-05, -1.173e-07, 4.407e-10, -5.779e-13, 0.0),
    2: (-0.988, -6.429e-05, 6.826e-08, -4.804e-09, 4.02e-11, -7.592e-14),
    3: (-0.6094, 4.891e-06, 1.699e-07, -2.416e-10, 5.664e-13, 0.0),
    4: (0.0, 1.132e-04, 4.594e-07, -3.55e-10, -8.878e-12, 0.0),
    20: (0.0, -1.53e-05, 7.722e-07, 2.27e-10, 1.883e-11, 0.0),
    21: (-3.326, 2.344e-05, 8.464e-07, -2.149e-09, 9.076e-11, 0.0),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (269.996, 2.5, (1.8061, 40.92)),  # 1
        (9.731, 8.809, None),
        (-30.47, 1.9, (1.5831, 59.38)),
        (62.995, 2.657, None),
        (24.49, 3.807, (1.8052, 25.42)),  # 5
        (226.586, d6, None),
        (55.084, 1.94, (1.5629, 50.41)),
        (-96.146, 3.921, None),
        (0.0, 1.0, None),  # 9: stop
        (18.267, 2.365, (1.658, 47.78)),  # 10
        (18.806, 2.281, (1.6386, 33.83)),
        (349.721, 1.551, None),
        (21.858, 2.397, (1.4875, 70.23)),
        (-35.685, 0.9, (1.9037, 31.32)),
        (12.087, 7.638, (1.497, 81.54)),  # 15
        (-16.936, 0.2, None),
        (-32.946, 2.921, (1.6129, 37)),
        (-11.868, 1.0, (1.883, 40.76)),
        (54.435, 0.35, None),
        (22.777, 5.755, (1.5825, 59.32)),  # 20
        (-21.28, d21, None),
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
