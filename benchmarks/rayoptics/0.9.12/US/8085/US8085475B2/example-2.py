"""US8085475B2/example-2: zoom lens, 16 elements, 7.205 to 13.617 mm, f/4 to 4.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d13, d23, d25, d28
    1: (7.2052, 4.00224, 59.1763, 19.1344, 1.9956, 2.5108, 5.1707, 15.386387),
    2: (9.904, 3.85285, None, 9.1208, 2.0689, 2.01, 10.9634, 15.389931),
    3: (13.6166, 4.0943, None, 1.8888, 1.2998, 1.85, 18.0525, 15.40279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.393507, -2.91092e-05, -9.83771e-08, -1.09494e-09, 7.8971e-12, -4.73408e-14),
    28: (0.0, 5.27176e-05, 2.51049e-07, -5.9752e-09, 8.53715e-11, -4.07934e-13),
}  # fmt: skip


def rows(d9, d13, d23, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.4702, 2.0, (1.8042, 46.5)),  # 1
        (20.0318, 6.2737, None),
        (28.5986, 1.8, (1.8042, 46.5)),
        (16.57, 2.7009, None),
        (20.5213, 1.7, (1.808, 40.9)),  # 5
        (11.4455, 8.0725, None),
        (-100.7502, 1.0, (1.497, 81.6)),
        (19.5801, 4.0041, (1.8061, 33.3)),
        (92.8867, d9, None),
        (18.8595, 0.7, (1.7433, 49.2)),  # 10
        (6.7434, 2.2504, (1.6727, 32.2)),
        (116.2534, 1.8956, None),
        (0.0, d13, None),  # 13: stop
        (595.9506, 0.7, (1.84666, 23.8)),
        (13.8268, 2.3462, (1.5168, 64.2)),  # 15
        (-21.1265, 1.3208, None),
        (-9.7039, 0.8, (1.5168, 64.2)),
        (20.9908, 2.8726, (1.497, 81.6)),
        (-15.7188, 0.2, None),
        (-58.6471, 1.9785, (1.497, 81.6)),  # 20
        (-20.6227, 0.2, None),
        (41.4694, 3.238, (1.497, 81.6)),
        (-20.8236, d23, None),
        (26.6475, 0.8, (1.51823, 59)),
        (17.5329, d25, None),  # 25
        (81.8202, 0.9, (1.80518, 25.5)),
        (27.2707, 3.5813, (1.523, 70.1)),
        (-40.3793, d28, None),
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
