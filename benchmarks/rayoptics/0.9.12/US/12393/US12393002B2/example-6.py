"""US12393002B2/example-6: zoom lens, 16 elements, 14.42 to 33.95 mm, f/4.08 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d24, d26, d28
    1: (14.42, 4.08, 56.33, 29.65, 5.3, 2.53, 7.71, 1.5),
    2: (23.99, 4.08, None, 8.75, 4.07, 3.95, 6.29, 12.92),
    3: (33.95, 4.12, None, 2.71, 2.19, 3.78, 6.46, 27.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 4.4796e-05, -3.48481e-07, 1.4404e-09, -3.42659e-12, 4.42059e-15, -2.38393e-18),
    4: (-0.648193, 5.3587e-05, -3.2136e-07, -3.48686e-10, 1.17717e-11, -5.28294e-14, 7.55482e-17),
    23: (0.0, -4.71833e-05, -8.44077e-08, 1.47111e-09, -1.06774e-11, 7.11865e-14, 0.0),
    24: (0.0, -7.69334e-06, -6.90014e-08, 1.57448e-09, -1.47829e-11, 8.11251e-14, 0.0),
    27: (0.0, 1.7489e-06, -3.81796e-09, 1.07601e-09, -1.19626e-11, 2.22566e-14, 0.0),
    28: (0.0, 9.96899e-06, -2.31241e-08, 1.03976e-09, -1.09841e-11, 2.47861e-14, 0.0),
}  # fmt: skip


def rows(d8, d17, d24, d26, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.865, 1.4, (1.7725, 49.6)),  # 1
        (17.863, 7.25, None),
        (46.917, 2.2, (1.58313, 59.4)),
        (14.743, 9.13, None),
        (-53.512, 1.0, (1.497, 81.5)),  # 5
        (62.328, 0.2, None),
        (33.031, 4.22, (1.834, 37.2)),
        (-1410.574, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (30.753, 0.9, (1.95375, 32.3)),  # 10
        (14.405, 5.01, (1.762, 40.1)),
        (178.071, 1.0, None),
        (28.952, 0.9, (1.72916, 54.7)),
        (14.47, 6.76, (1.51633, 64.1)),
        (-34.922, 1.48, None),  # 15
        (-34.13, 0.7, (1.55963, 61.2)),
        (75.243, d17, None),
        (37.725, 0.9, (1.804, 46.5)),
        (15.47, 4.31, (1.497, 81.5)),
        (110.9, 0.15, None),  # 20
        (26.976, 4.77, (1.497, 81.5)),
        (-40.41, 0.15, None),
        (217.132, 4.72, (1.497, 81.5)),
        (-22.828, d24, None),
        (-76007.456, 0.75, (1.804, 46.5)),  # 25
        (20.698, d26, None),
        (-170.981, 1.6, (1.854, 40.4)),
        (998.468, d28, None),
        (2090.313, 5.34, (1.497, 81.5)),
        (-51.796, 14.02, None),  # 30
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
