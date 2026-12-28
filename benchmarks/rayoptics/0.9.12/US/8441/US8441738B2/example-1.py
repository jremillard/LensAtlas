"""US8441738B2/example-1: zoom lens, 30 elements, 10.24 to 117.76 mm, f/1.84 to 2.05. RayOptics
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
STOP = 34  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d30, d33, d40, d47, d52
    1: (10.24, 1.84, 37.99, 4.89, 135.54, 1.98, 52.63, 0.53, 10.93),
    2: (23.25, 1.87, 18.99, 59.09, 57.04, 11.7, 54.51, 10.14, 14.04),
    3: (117.76, 2.05, 3.89, 123.71, 7.24, 1.96, 45.42, 14.61, 13.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-2072.84, 5.75534e-07, -1.00795e-09, 3.91571e-13),
    35: (-5.61247, 3.13222e-07, -2.37871e-10, -3.63131e-14),
}  # fmt: skip


def rows(d20, d30, d33, d40, d47, d52):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (194.131, 3.8, (1.7432, 49.3)),  # 1
        (89.363, 23.97, None),
        (691.989, 3.3, (1.6968, 55.5)),
        (143.254, 23.57, None),
        (-227.537, 3.2, (1.6516, 58.5)),  # 5
        (518.72, 0.2, None),
        (203.761, 11.24, (1.902, 25.1)),
        (-4800.252, 4.54, None),
        (-568.713, 5.54, (1.43387, 95.1)),
        (-312.827, 1.9, None),  # 10
        (10114.999, 20.47, (1.497, 81.5)),
        (-98.221, 3.6, (1.738, 32.3)),
        (-147.653, 18.03, None),
        (316.358, 3.8, (1.72342, 38)),
        (94.122, 16.99, (1.497, 81.5)),  # 15
        (-1630.001, 0.2, None),
        (146.42, 16.04, (1.43387, 95.1)),
        (-213.896, 0.2, None),
        (138.66, 5.52, (1.59282, 68.6)),
        (245.206, d20, None),  # 20
        (793.648, 2.0, (1.59282, 68.6)),
        (43.745, 0.5, (1.61937, 19.2)),
        (35.432, 10.04, None),
        (-59.368, 2.0, (1.59282, 68.6)),
        (112.755, 3.66, None),  # 25
        (-131.234, 2.7, (1.69895, 30.1)),
        (-90.627, 2.0, (1.497, 81.5)),
        (405.838, 0.2, None),
        (98.561, 4.6, (1.84666, 23.8)),
        (-812.569, d30, None),  # 30
        (-103.68, 1.7, (1.788, 47.4)),
        (224.901, 2.9, (1.84666, 23.9)),
        (-1478.278, d33, None),
        (0.0, 1.5, None),  # 34: stop
        (81.008, 7.2, (1.66672, 48.3)),  # 35
        (-69.499, 2.0, (1.497, 81.5)),
        (40.073, 0.55, None),
        (41.126, 8.73, (1.497, 81.5)),
        (-105.657, 1.8, (1.804, 46.6)),
        (-224.863, d40, None),  # 40
        (2657.404, 5.68, (1.80809, 22.8)),
        (-66.118, 0.2, None),
        (-87.856, 2.0, (1.902, 25.1)),
        (50.774, 8.93, (1.497, 81.5)),
        (-120.42, 0.2, None),  # 45
        (251.215, 3.0, (1.80809, 22.8)),
        (-1608.768, d47, None),
        (65.187, 11.0, (1.497, 81.5)),
        (-55.325, 1.8, (1.902, 25.1)),
        (417.556, 0.2, None),  # 50
        (155.828, 6.69, (1.80809, 22.8)),
        (-91.498, d52, None),
        (0.0, 50.0, (1.6968, 55.5)),
        (0.0, 19.0, (1.51633, 64.1)),
        (0.0, 10.08, None),  # 55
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
