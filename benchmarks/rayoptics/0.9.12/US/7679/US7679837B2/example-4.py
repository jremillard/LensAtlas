"""US7679837B2/example-4: zoom lens, 15 elements, 4.76 to 114.24 mm, f/2.88 to 4.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d25, d31
    1: (4.76, 2.88, 38.5795, 0.7, 24.392, 2.992, 2.626, 0.596412),
    2: (23.324, 3.834, None, 17.695, 3.181, 22.045, 14.982, 0.59086),
    3: (114.24, 4.422, None, 52.835, 2.0, 25.218, 2.5, 0.591675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 2.3475e-05, -2.3434e-07, 1.0334e-08, -4.2607e-11),
    16: (0.0, -3.9975e-05, 5.433e-07, -1.7529e-08, 3.5485e-10),
    21: (0.0, -9.4971e-04, -1.7946e-05, -2.8027e-07, -2.6674e-09),
    22: (0.0, -4.8964e-04, -1.4059e-05, 6.7553e-08, 6.1306e-09),
    26: (0.0, 5.5693e-05, 1.6545e-04, -1.0783e-05, 1.9788e-07),
    27: (0.0, 3.1217e-04, 2.404e-04, -1.5976e-05, 2.9153e-07),
}  # fmt: skip


def rows(d5, d14, d22, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.356, 1.6, (1.8045, 39.6)),  # 1
        (45.438, 5.73, (1.497, 81.6)),
        (-259.67, 0.1, None),
        (42.109, 4.291, (1.497, 81.6)),
        (216.139, d5, None),  # 5
        (37.515, 1.014, (1.80518, 25.5)),
        (9.265, 3.926, None),
        (134.57, 1.0, (1.80518, 25.5)),
        (19.219, 3.386, None),
        (-14.598, 0.801, (1.56883, 56)),  # 10
        (13.367, 3.332, (1.84666, 23.8)),
        (-19.256, 1.886, None),
        (-9.871, 0.8, (1.58913, 61.2)),
        (-31.794, d14, None),
        (0.0, 1.3, None),  # 15: stop
        (8.602, 3.971, (1.58913, 61.2)),
        (214.849, 0.1, None),
        (17.252, 5.333, (1.497, 81.6)),
        (-7.5, 2.615, (1.90366, 31.3)),
        (-122.455, 2.284, None),  # 20
        (23.203, 2.406, (1.53048, 55.7)),
        (20.704, d22, None),
        (35.111, 2.323, (1.5168, 64.2)),
        (-14.879, 1.0, (1.92286, 20.9)),
        (-19.321, d25, None),  # 25
        (-10.906, 1.15, (1.6028, 28.3)),
        (-10.351, 0.3, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, 0.1, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
