"""US11194137B2/data-2: zoom lens, 15 elements, 8.05 to 15.21 mm, f/3.79 to 4.59. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d28
    1: (8.05, 3.79, 88.65, 21.89, 21.01),
    2: (15.21, 4.59, None, 5.61, 35.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.73829e-07, 5.15267e-08, -4.3438e-10, 3.47894e-12),
    15: (0.0, -6.78871e-05, 1.91141e-07, -4.72531e-09, 6.39557e-11),
}  # fmt: skip


def rows(d10, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.936, 2.0, (1.7725, 49.6)),  # 1
        (12.536, 11.83, None),
        (162.258, 1.2, (1.76385, 48.5)),
        (30.248, 5.02, None),
        (-46.631, 1.0, (1.76385, 48.5)),  # 5
        (42.873, 0.15, None),
        (30.728, 4.96, (1.7876, 23.4)),
        (-37.223, 2.13, None),
        (-32.812, 1.0, (1.68893, 31.1)),
        (-157.802, d10, None),  # 10
        (0.0, 1.58, None),
        (24.858, 3.81, (1.60342, 38)),
        (-9.286, 0.6, (1.90315, 29.8)),
        (-78.312, 0.5, None),
        (34.215, 2.97, (1.58313, 59.4)),  # 15
        (-14.358, 1.97, None),
        (0.0, 2.23, None),  # 17: stop
        (32.205, 1.61, (1.80809, 22.8)),
        (-61.211, 0.5, (1.8044, 39.6)),
        (15.056, 2.54, None),  # 20
        (-29.004, 0.6, (1.85478, 24.8)),
        (20.886, 4.06, (1.5927, 35.3)),
        (-28.837, 0.15, None),
        (283.566, 1.89, (1.5927, 35.3)),
        (-125.496, 0.15, None),  # 25
        (23.175, 0.9, (1.83481, 42.7)),
        (14.669, 5.1, (1.59522, 67.7)),
        (-709.918, d28, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
