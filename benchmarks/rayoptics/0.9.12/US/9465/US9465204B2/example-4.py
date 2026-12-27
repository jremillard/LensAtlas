"""US9465204B2/example-4: zoom lens, 8 elements, 14.323 to 41.582 mm, f/3.65 to 5.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.323, 3.645, 41.85, 17.997, 1.268, 10.105),
    2: (24.252, 4.697, None, 7.188, 5.104, 13.679),
    3: (41.582, 5.798, None, 0.5, 11.309, 18.785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.6785e-05, -8.8705e-07, -9.605e-10, -8.1513e-13),
    4: (0.0, 5.6775e-05, -1.1574e-06, -1.5695e-11, 0.0),
    7: (0.0, -2.4426e-05, -3.5991e-07, 1.4222e-08, -7.55e-10),
    8: (0.0, 8.751e-05, -3.4669e-07, 3.1047e-10, -5.2955e-10),
    13: (0.0, -4.2631e-04, 8.4142e-06, 8.5933e-08, -1.9e-09),
    14: (0.0, -4.7992e-04, 9.9258e-06, -5.6689e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.846, 0.5, (1.7725, 49.6)),  # 1
        (10.08, 4.15, None),
        (-40.189, 0.76, (1.53071, 55.69)),
        (38.53, 0.19, None),
        (17.821, 1.7, (2.00069, 25.46)),  # 5
        (37.691, d6, None),
        (12.147, 2.711, (1.74156, 49.21)),
        (-62.74, 1.0, None),
        (0.0, 1.12, None),  # 9: stop
        (136.852, 0.52, (1.74951, 35.33)),  # 10
        (6.962, 4.2, (1.497, 81.54)),
        (-15.588, d12, None),
        (47.328, 0.4, (1.53071, 55.69)),
        (10.352, d14, None),
        (-99.929, 2.3, (1.83481, 42.73)),  # 15
        (-26.85, 15.335, None),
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
