"""US8988783B2/example-6: zoom lens, 14 elements, 12.24 to 39.2 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d23
    1: (12.24, 2.88, 44.225, 0.7889, 22.7125, 1.35, 5.1703),
    2: (21.83, 2.88, None, 4.3136, 8.3799, 5.7892, 11.1275),
    3: (39.2, 2.88, None, 26.976, 1.4979, 10.335, 12.0939),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-30.3282, 1.6412e-05, -1.5054e-08, 4.7817e-11, 3.1917e-15),
    5: (0.2523, -1.5553e-05, -7.1448e-08, -6.9036e-11, -4.4021e-12),
    13: (-0.8439, -1.981e-05, 1.3073e-07, -3.9374e-10, 0.0),
    14: (0.0127, -1.0891e-05, 2.1774e-07, -6.3195e-10, 0.0),
    19: (-0.9724, -3.8175e-05, 2.2535e-07, -4.1137e-11, 0.0),
    20: (-0.3035, 2.5928e-06, 5.5275e-08, 3.9585e-10, 0.0),
    23: (0.1505, 1.6098e-06, -8.1488e-08, -9.6226e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d20, d23):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.245, 2.4, (1.84666, 23.78)),  # 1
        (42.8118, 7.785, (1.7725, 49.6)),
        (228.7714, d3, None),
        (136.5007, 1.5, (1.8061, 40.92)),
        (13.5581, 8.045, None),  # 5
        (-26.5143, 1.2, (1.497, 81.54)),
        (30.9005, 0.15, None),
        (28.8989, 3.96, (1.84666, 23.78)),
        (-116.0515, 1.887, None),
        (-20.9956, 1.1, (1.72916, 54.68)),  # 10
        (-37.9263, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (29.9636, 3.847, (1.7432, 49.29)),
        (-221.6927, 3.129, None),
        (22.3875, 4.889, (1.497, 81.54)),  # 15
        (-62.696, 0.15, None),
        (68.0048, 1.2, (2.00069, 25.46)),
        (17.4694, 1.114, None),
        (16.744, 5.603, (1.497, 81.54)),
        (-23.8855, d20, None),  # 20
        (-505.4659, 2.129, (1.84666, 23.78)),
        (-25.5434, 1.0, (1.7432, 49.29)),
        (15.7082, d23, None),
        (42.0268, 7.068, (1.64, 60.08)),
        (-23.8254, 0.15, None),  # 25
        (-29.7116, 1.5, (1.84666, 23.78)),
        (-57.3284, 11.2628, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
