"""US9897788B2/example-1: zoom lens, 14 elements, 12.4 to 12.49 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d2, d4, d6, d12, d18, d28
    1: (12.4, 4.12, 60.18, 11.98, 19.0, 4.48, 22.94, 3.23, 38.39),
    2: (16.79, 4.12, 52.18, 11.98, 19.0, 4.48, 9.09, 2.59, 47.46),
    3: (21.5, 4.12, 45.18, 11.98, 19.0, 4.48, 0.5, 2.52, 57.21),
    4: (12.49, 4.12, 59.99, 17.52, 5.46, 12.48, 22.94, 3.23, 38.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.811999, -5.33236e-06, -1.54255e-08, 5.34143e-11, -9.97157e-14, 9.05261e-17, -3.32091e-20),
    6: (0.254156, 7.12178e-06, -1.59282e-08, 1.62261e-11, -2.78597e-15, -1.52035e-17, 0.0),
    26: (9.02795, 2.22817e-05, 3.81811e-08, 8.05195e-09, -1.05e-10, 8.79476e-13, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d12, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.454, 2.5, (1.883, 40.8)),  # 1
        (30.651, d2, None),
        (40.238, 2.0, (1.76385, 48.5)),
        (22.503, d4, None),
        (40.816, 2.5, (1.883, 40.8)),  # 5
        (33.127, d6, None),
        (51.038, 1.5, (1.497, 81.5)),
        (17.217, 8.71, None),
        (-44.249, 1.5, (1.497, 81.5)),
        (36.231, 0.5, None),  # 10
        (31.834, 4.95, (1.834, 37.2)),
        (-181.295, d12, None),
        (0.0, 0.0, None),
        (21.63, 1.0, (1.84666, 23.9)),
        (14.145, 5.64, (1.6134, 44.3)),  # 15
        (-34.977, 1.8, None),
        (-28.664, 1.0, (1.7725, 49.6)),
        (182.134, d18, None),
        (0.0, 5.63, None),  # 19: stop
        (37.342, 1.0, (1.91082, 35.3)),  # 20
        (10.591, 6.27, (1.72825, 28.5)),
        (101.844, 1.0, None),
        (0.0, 0.5, None),
        (19.607, 7.7, (1.497, 81.5)),
        (-19.134, 0.5, None),  # 25
        (-31.474, 1.0, (1.834, 37.2)),
        (15.685, 5.92, (1.497, 81.5)),
        (-26.032, d28, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
