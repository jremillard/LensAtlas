"""US12399352B2/example-3: zoom lens, 14 elements, 18.58 to 53.71 mm, f/4.12 to 6.48. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d13, d16, d21, d23, d25, d27
    1: (18.58, 4.12, 48.12, 0.68, 29.09, 3.27, 1.29, 2.86, 7.39, 2.76, 17.48),
    2: (32.05, 5.11, None, 12.12, 10.59, 2.82, 1.74, 2.62, 7.63, 14.94, 18.34),
    3: (53.71, 6.48, None, 30.02, 1.2, 2.27, 2.29, 1.18, 9.07, 33.51, 18.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, -5.69002e-05, 6.85123e-07, -1.19315e-08, 5.69105e-11),
    25: (0.0, -4.72971e-05, 4.93848e-07, -7.65618e-09, 3.03899e-11),
}  # fmt: skip


def rows(d2, d10, d13, d16, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.488, 4.01, (1.62299, 58.1)),  # 1
        (787.505, d2, None),
        (93.036, 1.5, (1.881, 40.1)),
        (21.56, 4.33, None),
        (67.274, 1.3, (1.7725, 49.6)),  # 5
        (18.92, 6.91, None),
        (-46.884, 1.2, (1.497, 81.6)),
        (49.769, 0.25, None),
        (34.412, 5.29, (1.91082, 35.3)),
        (-116.738, d10, None),  # 10
        (25.538, 3.01, (1.8042, 46.5)),
        (130.744, 2.0, None),
        (0.0, d13, None),  # 13: stop
        (22.282, 4.28, (1.61772, 49.8)),
        (-25.543, 0.7, (1.90366, 31.3)),  # 15
        (20.283, d16, None),
        (26.54, 0.9, (1.8707, 40.7)),
        (15.778, 4.02, (1.55032, 75.5)),
        (-53.046, 0.5, None),
        (48.504, 3.69, (1.90366, 31.3)),  # 20
        (-128.074, d21, None),
        (39.053, 1.2, (1.8707, 40.7)),
        (18.982, d23, None),
        (-97.282, 2.5, (1.5311, 55.9)),
        (-63.1, d25, None),  # 25
        (-51.286, 3.72, (1.54072, 47.2)),
        (-36.73, d27, None),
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
