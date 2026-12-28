"""US8665531B2/example-1: zoom lens, 19 elements, 72.48 to 200.68 mm, f/4.58 to 5.39. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d19, d26, d31
    1: (72.48, 4.58, 16.62, 2.29, 9.16, 3.26, 8.66, 13.79, 2.21),
    2: (135.49, 4.94, 9.07, 34.35, 4.96, 10.76, 5.35, 11.84, 4.16),
    3: (290.86, 5.85, 4.25, 60.74, 0.99, 17.35, 2.73, 0.99, 15.01),
    4: (100.37, 4.63, 12.16, 20.58, 6.83, 7.28, 6.96, 13.25, 2.75),
    5: (200.68, 5.39, 6.15, 49.62, 3.3, 14.26, 3.52, 7.64, 8.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 1.93579e-06, -4.61734e-09, -6.71788e-12),
}  # fmt: skip


def rows(d7, d12, d16, d19, d26, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.85, None),  # 1
        (93.685, 3.77, (1.51823, 59)),
        (296.982, 0.15, None),
        (67.271, 2.2, (1.84666, 23.8)),
        (43.225, 0.8, (1.76498, 15)),  # 5
        (46.301, 10.0, (1.48749, 70.2)),
        (2399.304, d7, None),
        (1715.304, 1.1, (1.85026, 32.3)),
        (46.248, 2.02, None),
        (-51.935, 0.9, (1.804, 46.6)),  # 10
        (28.909, 3.19, (1.84666, 23.9)),
        (-758.867, d12, None),
        (29.395, 1.3, (1.80518, 25.4)),
        (19.377, 5.87, (1.58313, 59.4)),
        (-69.703, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-21.862, 1.9, (1.58913, 61.1)),
        (29.917, 2.56, (1.80518, 25.4)),
        (118.022, d19, None),
        (-463.65, 3.83, (1.58313, 59.4)),  # 20
        (-25.424, 0.15, None),
        (79.108, 5.16, (1.48749, 70.2)),
        (-22.615, 1.0, (1.84666, 23.9)),
        (-59.639, 0.15, None),
        (40.122, 3.64, (1.56384, 60.7)),  # 25
        (-260.994, d26, None),
        (-152.152, 1.1, (1.83481, 42.7)),
        (32.43, 1.43, None),
        (89.79, 4.38, (1.80518, 25.4)),
        (-26.311, 1.1, (1.83481, 42.7)),  # 30
        (50.788, d31, None),
        (40.319, 3.53, (1.51742, 52.4)),
        (98.386, 39.98, None),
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
