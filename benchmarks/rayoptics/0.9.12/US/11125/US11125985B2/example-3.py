"""US11125985B2/example-3: zoom lens, 28 elements, 29.022 to 100.124 mm, f/2.74 to 2.75. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d34
    1: (29.022, 2.74, 39.6, 1.442, 4.648, 41.553, 21.503),
    2: (100.124, 2.75, None, 64.241, 1.513, 1.616, 1.776),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 4.3000648e-07, -8.2443888e-11, 4.3152167e-14, -1.8637084e-17, 4.7880576e-21, -6.049924e-25, 9.5140393e-31, 1.3245182e-32, -2.2181143e-36),
    16: (0.0, -7.3930517e-07, -1.3102806e-10, -2.4791192e-13, 1.9703935e-16, -1.2514383e-19, 2.3601526e-23, 4.0913921e-28, 6.7513066e-32, 2.1146376e-36),
    18: (0.0, 2.6473383e-07, -6.1756994e-10, 7.9388612e-12, -3.705062e-14, 9.0322833e-17, -8.8523756e-20, 1.7732453e-25, -1.1012843e-27, 2.9369501e-33),
}  # fmt: skip


def rows(d17, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (191.78045, 2.9, (1.7725, 49.6)),  # 1
        (49.74501, 26.241, None),
        (-92.58733, 2.4, (1.618, 63.33)),
        (-1130.51571, 0.528, None),
        (106.37599, 4.46, (1.56732, 42.84)),  # 5
        (179.15187, 2.842, None),
        (163.36873, 12.49, (1.437, 95.1)),
        (-137.01357, 0.13, None),
        (173.88007, 2.46, (1.84666, 23.78)),
        (111.63652, 14.847, None),  # 10
        (62.88399, 13.78, (1.437, 95.1)),
        (1082.06862, 0.562, None),
        (535.23816, 2.4, (1.8485, 43.79)),
        (197.489, 9.71, (1.437, 95.1)),
        (-146.18434, 0.144, None),  # 15
        (75.79741, 5.61, (1.57099, 50.8)),
        (260.59055, d17, None),
        (120.982, 1.19, (1.90366, 31.31)),
        (30.39833, 7.22, None),
        (-102.70774, 1.15, (1.55032, 75.5)),  # 20
        (34.672, 5.68, (2.0509, 26.94)),
        (0.0, 3.951, None),
        (-43.47989, 1.78, (1.7552, 27.51)),
        (-36.818, 0.71, (1.755, 52.32)),
        (328.63635, d25, None),  # 25
        (435.59798, 4.71, (1.437, 95.1)),
        (-50.077, 1.14, (1.80518, 25.46)),
        (-59.18006, d28, None),
        (0.0, 1.68, None),  # 29: stop
        (250.78233, 2.9, (1.8919, 37.13)),  # 30
        (-160.07896, 0.118, None),
        (44.93882, 9.7, (1.48749, 70.24)),
        (-55.707, 0.5, (1.8485, 43.79)),
        (137.68892, d34, None),
        (59.79724, 7.59, (1.59349, 67)),  # 35
        (-93.44633, 0.663, None),
        (920.02516, 1.2, (1.8485, 43.79)),
        (46.894, 7.15, (1.84666, 23.83)),
        (-199.62733, 0.243, None),
        (45.04781, 8.22, (1.53775, 74.7)),  # 40
        (-55.707, 1.08, (1.84666, 23.78)),
        (29.26807, 2.057, None),
        (41.2192, 13.19, (1.437, 95.1)),
        (-23.314, 1.01, (1.65412, 39.68)),
        (233.59096, 3.361, None),  # 45
        (-637.99182, 1.14, (1.717, 47.93)),
        (83.535, 4.22, (1.80518, 25.46)),
        (-165.35896, 1.0, None),
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 38.591, None),  # 50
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
