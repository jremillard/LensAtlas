"""US9097880B2/example-1: zoom lens, 7 elements, 18.2 to 46.35 mm, f/3.61 to 6.47. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d15, d19
    1: (18.2, 3.61, 36.83, 20.69, 1.77, 10.74, 8.38, 0.490014),
    2: (32.56, 5.04, 22.71, 7.19, 1.09, 10.86, 16.68, 0.48413),
    3: (46.35, 6.47, 16.39, 2.83, 0.42, 10.23, 25.72, 0.463472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.05597e-06, 1.25558e-07, -1.50164e-09, 6.60752e-12),
    6: (0.0, -7.49169e-05, -3.83056e-07, -5.11542e-09, 0.0),
    7: (0.0, 9.58427e-06, 0.0, 0.0, 0.0),
    14: (0.0, -6.87375e-06, -1.8728e-07, 2.83233e-09, 0.0),
}  # fmt: skip


def rows(d4, d5, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (630.93, 2.0, (1.85135, 40.1)),  # 1
        (14.274, 2.71, None),
        (16.615, 2.7, (1.92286, 20.9)),
        (28.019, d4, None),
        (0.0, d5, None),  # 5: stop
        (9.988, 2.8, (1.59201, 67)),
        (57.271, 0.86, None),
        (18.862, 0.9, (1.84666, 23.8)),
        (9.964, 0.76, None),
        (19.817, 1.7, (1.55332, 71.7)),  # 10
        (-40.328, d11, None),
        (-133.988, 1.8, (1.80518, 25.4)),
        (-24.167, 2.15, None),
        (-12.621, 1.1, (1.80139, 45.5)),
        (-70.306, d15, None),  # 15
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d19, None),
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
