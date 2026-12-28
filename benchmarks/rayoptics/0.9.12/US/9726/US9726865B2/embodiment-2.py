"""US9726865B2/embodiment-2: zoom lens, 16 elements, 28.82 to 102.34 mm, f/3.6 to 5.7. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.82, 3.6, 38.0, 3.157, 19.652, 1.5, 11.402, 43.229786),
    2: (54.96, 4.6, 21.1, 17.72, 7.807, 7.612, 5.289, 58.618923),
    3: (102.34, 5.7, 11.6, 37.355, 1.7, 11.179, 1.723, 78.100198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.748e-06, 3.368e-09, -2.702e-11, 2.669e-13),
    24: (0.0, -6.024e-06, -2.658e-08, 6.928e-10, -3.893e-13),
    25: (0.0, 9.253e-06, -1.513e-09, 2.079e-10, 1.394e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (317.915, 1.5, (1.84666, 23.8)),  # 1
        (114.678, 4.82, (1.72916, 54.7)),
        (-779.948, 0.1, None),
        (44.79, 4.44, (1.788, 47.4)),
        (60.024, d5, None),  # 5
        (61.391, 0.4, (1.52972, 42.7)),
        (61.391, 1.1, (1.883, 40.8)),
        (15.081, 6.13, None),
        (-51.515, 0.82, (1.72916, 54.7)),
        (48.231, 0.49, None),  # 10
        (29.5, 4.41, (1.76182, 26.5)),
        (-32.699, 0.61, None),
        (-23.744, 0.8, (1.883, 40.8)),
        (-102.204, d14, None),
        (0.0, 3.66, None),  # 15: stop
        (53.039, 3.31, (1.618, 63.4)),
        (-52.837, 0.1, None),
        (25.42, 1.0, (1.80518, 25.4)),
        (14.919, 5.78, (1.497, 81.6)),
        (-115.174, d20, None),  # 20
        (-52.243, 2.25, (1.762, 40.1)),
        (19.185, 2.92, (1.84666, 23.8)),
        (124.09, d23, None),
        (154.222, 5.85, (1.618, 63.4)),
        (-27.944, 0.1, None),  # 25
        (-100.959, 1.0, (1.60342, 38)),
        (16.991, 7.5, (1.51633, 64.1)),
        (194.847, d28, None),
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
