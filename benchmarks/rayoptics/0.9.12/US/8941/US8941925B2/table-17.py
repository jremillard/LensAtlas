"""US8941925B2/table-17: zoom lens, 13 elements, 4.4 to 125.97 mm, f/3.5 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d23, d25, d27
    1: (4.4, 3.5, 41.4, 0.5, 28.127, 2.216, 2.308, 3.0, 1.133214),
    2: (23.54, 5.7, 9.3, 20.222, 11.144, 2.092, 3.822, 11.465, 1.141551),
    3: (125.97, 6.1, 1.8, 34.728, 0.5, 2.0, 10.658, 6.997, 1.144407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.379e-04, 2.739e-05, -6.431e-07, 0.0),
    9: (0.0, -5.677e-04, 2.33e-05, -6.858e-07, 0.0),
    13: (-1.0, 4.327e-06, -6.376e-07, -1.742e-07, -6.569e-08),
    14: (0.0, 2.375e-04, -3.033e-06, -1.84e-06, 0.0),
    22: (0.0, -5.517e-04, -7.009e-06, 4.718e-07, 0.0),
    23: (0.0, -8e-04, -4.699e-06, -5.869e-07, 0.0),
    24: (0.0, -9.263e-04, -3.292e-05, -7.583e-07, -1.009e-07),
    25: (0.0, -1.2e-03, -2.441e-05, -2.053e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.127, 1.4, (1.91082, 35.2)),  # 1
        (28.427, 4.145, (1.437, 95.1)),
        (-295.287, 0.1, None),
        (27.741, 3.188, (1.497, 81.6)),
        (167.781, d5, None),  # 5
        (-347.569, 1.0, (1.883, 40.8)),
        (5.631, 3.223, None),
        (-20.11, 0.8, (1.80139, 45.5)),
        (32.428, 0.1, None),
        (21.246, 1.903, (1.92286, 20.9)),  # 10
        (-35.676, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (6.175, 3.65, (1.58913, 61.2)),
        (-12.377, 0.1, None),
        (37.49, 2.044, (1.59282, 68.6)),  # 15
        (-7.898, 0.5, (1.883, 40.8)),
        (5.079, 0.177, None),
        (6.063, 2.296, (1.437, 95.1)),
        (-7.712, d19, None),
        (1117.352, 0.5, (1.83481, 42.7)),  # 20
        (6.747, 0.1, None),
        (8.643, 1.174, (1.82115, 24.1)),
        (22.452, d23, None),
        (14.7, 1.285, (1.54358, 55.7)),
        (32.34, d25, None),  # 25
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d27, None),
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
