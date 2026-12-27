"""US10018814B2/example-10: zoom lens, 16 elements, 16.48 to 58.2 mm, f/2.88 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28, d30
    1: (16.48, 2.88, 40.8, 1.0, 18.828, 3.0, 2.518, 2.858, 13.035),
    2: (34.61, 4.0, None, 12.229, 5.162, 6.584, 6.412, 13.885, 13.326),
    3: (58.2, 4.12, None, 24.863, 0.8, 7.754, 13.599, 10.268, 20.633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.0, -4.94676e-05, 3.71757e-07, -1.44242e-09, -1.29921e-11),
    7: (1.0, -6.8791e-05, 4.47896e-07, -3.21751e-09, 0.0),
    10: (1.0, -2.34156e-05, -1.78545e-08, 2.23796e-10, -2.47091e-12),
    16: (1.0, 2.60151e-05, 1.85464e-08, 4.45711e-10, -2.73163e-12),
    21: (1.0, -5.37696e-05, -4.53146e-07, 5.81104e-09, -3.49284e-11),
    22: (1.0, -6.0716e-05, -5.1019e-07, 8.74421e-09, -5.59878e-11),
    24: (1.0, -3.13598e-06, 3.51177e-08, -2.23705e-09, 1.68047e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.78243, 1.5, (1.94594, 18)),  # 1
        (35.86372, 7.402, (1.804, 46.6)),
        (189.18021, d3, None),
        (65.76146, 1.0, (1.804, 46.6)),
        (11.29701, 9.472, None),  # 5
        (-33.17281, 1.0, (1.72903, 54)),
        (76.054, 0.811, None),
        (77.87737, 2.053, (1.94594, 18)),
        (-132.46424, d9, None),
        (47.23987, 3.2, (1.72903, 54)),  # 10
        (-56.29315, 1.8, None),
        (0.0, 1.5, None),  # 12: stop
        (27.78078, 3.6, (1.48749, 70.3)),
        (56.24176, 1.0, (1.78472, 25.6)),
        (27.11197, 1.2, None),  # 15
        (53.80018, 2.71, (1.72903, 54)),
        (13.92675, 5.537, (1.49782, 82.6)),
        (-25.09848, d18, None),
        (45.339, 1.837, (1.49782, 82.6)),
        (1599.9608, d20, None),  # 20
        (45.65101, 2.532, (1.55332, 71.7)),
        (-1447.1091, 1.5, None),
        (-452.24207, 1.0, (1.8208, 42.7)),
        (20.22114, 2.4, None),
        (28.39789, 2.688, (1.59319, 67.9)),  # 25
        (71.9235, 4.215, None),
        (27.166, 4.2, (1.48749, 70.3)),
        (-4665.165, d28, None),
        (-38.79932, 0.9, (1.71736, 29.6)),
        (-56.54936, d30, None),  # 30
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
