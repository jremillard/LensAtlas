"""US11073684B2/data-2: zoom lens, 11 elements, 16.37 to 53.28 mm, f/3.84 to 5.84. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d12, d14, d21
    1: (16.37, 3.84, 31.42, 1.0, 20.26, 6.26, 2.22, 35.6),
    2: (34.52, 4.98, 16.16, 15.73, 6.37, 6.33, 1.85, 50.02),
    3: (53.28, 5.84, 10.63, 27.04, 2.3, 6.54, 1.27, 59.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.40292e-06, -1.0186e-08, 9.24689e-12, 0.0, 0.0),
    20: (0.0, -2.08307e-04, 2.9106e-06, -1.29153e-07, 3.29179e-09, -3.47581e-11),
    21: (-39.1679, 1.29989e-04, 7.26953e-07, -4.36629e-08, 2.14923e-09, -2.27788e-11),
}  # fmt: skip


def rows(d3, d9, d12, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.263, 1.5, (1.84666, 23.8)),  # 1
        (38.708, 5.77, (1.6516, 58.5)),
        (307.011, d3, None),
        (38.523, 1.1, (1.95375, 32.3)),
        (10.858, 6.82, None),  # 5
        (-40.949, 0.9, (1.65844, 50.9)),
        (27.291, 1.0, None),
        (22.625, 2.65, (1.89286, 20.4)),
        (346.462, d9, None),
        (-144.105, 1.5, (1.48749, 70.2)),  # 10
        (-31.973, 1.5, None),
        (0.0, d12, None),  # 12: stop
        (-34.224, 0.8, (1.7725, 49.6)),
        (-267.275, d14, None),
        (11.193, 4.16, (1.497, 81.5)),  # 15
        (82.62, 0.3, None),
        (21.75, 4.18, (1.53775, 74.7)),
        (-18.579, 1.0, (1.90366, 31.3)),
        (-25.563, 0.54, None),
        (-95.955, 1.0, (1.8322, 40.1)),  # 20
        (30.818, d21, None),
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
