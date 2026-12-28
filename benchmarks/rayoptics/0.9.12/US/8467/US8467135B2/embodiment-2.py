"""US8467135B2/embodiment-2: zoom lens, 18 elements, 15.5 to 82.17 mm, f/3.53 to 5.85. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d21, d24, d31
    1: (15.5, 3.53, 41.39, 2.4, 17.46, 1.69, 11.13, 35.46),
    2: (37.96, 4.67, 19.79, 22.01, 7.8, 8.6, 4.22, 45.51),
    3: (82.17, 5.85, 9.44, 35.47, 1.93, 12.25, 0.57, 57.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.27383e-05, -1.94337e-07, 5.58378e-10, -7.6075e-13),
    22: (0.0, 1.22082e-06, -1.51414e-08, -1.23396e-09, 2.56497e-11),
    29: (0.0, 1.3658e-05, 7.98818e-10, -3.66214e-11, 5.68128e-14),
}  # fmt: skip


def rows(d5, d15, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.486, 1.9, (1.84666, 23.8)),  # 1
        (51.175, 7.33, (1.618, 63.4)),
        (390.135, 0.15, None),
        (44.425, 5.07, (1.804, 46.6)),
        (104.789, d5, None),  # 5
        (144.729, 0.05, (1.5164, 52.2)),
        (73.635, 1.2, (1.883, 40.8)),
        (10.743, 5.84, None),
        (-28.262, 0.9, (1.883, 40.8)),
        (31.401, 0.15, None),  # 10
        (24.422, 5.07, (1.8061, 33.3)),
        (-26.192, 0.56, None),
        (-20.525, 0.9, (1.804, 46.6)),
        (74.657, 2.99, (1.80518, 25.4)),
        (-38.539, d15, None),  # 15
        (0.0, 1.18, None),  # 16: stop
        (33.996, 4.0, (1.62588, 35.7)),
        (-31.0, 0.15, None),
        (31.669, 3.11, (1.497, 81.5)),
        (-22.214, 0.9, (1.84666, 23.8)),  # 20
        (292.753, d21, None),
        (-40.156, 1.1, (1.85135, 40.1)),
        (19.401, 2.21, (1.84666, 23.8)),
        (149.411, d24, None),
        (37.445, 5.46, (1.48749, 70.2)),  # 25
        (-24.749, 0.15, None),
        (63.867, 5.78, (1.48749, 70.2)),
        (-18.806, 1.6, (1.834, 37.2)),
        (258.479, 0.8, None),
        (-151.302, 2.83, (1.48749, 70.2)),  # 30
        (-30.761, d31, None),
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
