"""US10168546B2/example-3: zoom lens, 28 elements, 50 to 999.99 mm, f/4.52 to 7.42. RayOptics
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
STOP = 38

POSITIONS = {  # focal length, F-number, half field, d14, d25, d31, d37
    1: (50.0, 4.52, 17.28, 5.0, 163.4, 25.51, 1.99),
    2: (505.0, 4.57, 1.76, 118.87, 44.78, 5.33, 26.93),
    3: (999.99, 7.42, 0.89, 131.66, 3.0, 39.19, 22.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    29: (997.936, 1.35998e-07, 1.65446e-12, -1.39892e-12, 3.35061e-15, -4.12714e-18),
}  # fmt: skip


def rows(d14, d25, d31, d37):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (249.123, 17.82, (1.43387, 95.1)),  # 1
        (-454.251, 0.7, None),
        (250.827, 15.18, (1.43387, 95.1)),
        (-584.838, 1.0, None),
        (-471.387, 4.0, (1.72047, 34.7)),  # 5
        (656.783, 14.39, None),
        (241.946, 10.44, (1.43387, 95.1)),
        (-12435.993, 0.2, None),
        (198.376, 10.96, (1.43875, 94.9)),
        (17517.083, 2.5, (1.72047, 34.7)),  # 10
        (705.365, 2.95, None),
        (1746.277, 6.6, (1.76182, 26.5)),
        (-556.986, 2.2, (1.618, 63.3)),
        (238.913, d14, None),
        (-1112.512, 1.8, (1.816, 46.6)),  # 15
        (81.891, 3.67, None),
        (359.063, 7.35, (1.72047, 34.7)),
        (-57.106, 1.5, (1.59522, 67.7)),
        (155.243, 3.42, None),
        (-110.746, 1.5, (1.59522, 67.7)),  # 20
        (58.334, 0.1, None),
        (49.169, 6.05, (1.72047, 34.7)),
        (2572.247, 2.77, None),
        (-76.882, 1.4, (1.59522, 67.7)),
        (94.436, d25, None),  # 25
        (122.675, 6.16, (1.618, 63.3)),
        (-83.957, 0.11, None),
        (-88.368, 1.5, (1.834, 37.2)),
        (803.207, 0.2, None),
        (136.277, 4.96, (1.497, 81.5)),  # 30
        (-141.054, d31, None),
        (61.538, 5.33, (1.48749, 70.2)),
        (467.848, 0.2, None),
        (75.701, 1.5, (1.72047, 34.7)),
        (45.508, 2.22, None),  # 35
        (76.311, 5.06, (1.497, 81.5)),
        (-471.899, d37, None),
        (0.0, 10.52, None),  # 38: stop
        (603.249, 1.4, (1.883, 40.8)),
        (40.511, 0.15, None),  # 40
        (35.623, 4.1, (1.80518, 25.4)),
        (-171.923, 3.93, None),
        (-109.907, 1.5, (1.91082, 35.3)),
        (42.716, 33.0, None),
        (90.19, 6.4, (1.497, 81.5)),  # 45
        (-53.378, 5.55, None),
        (-138.468, 4.0, (1.883, 40.8)),
        (42.246, 5.87, (1.60342, 38)),
        (-797.006, 0.15, None),
        (114.94, 7.38, (1.51742, 52.4)),  # 50
        (-35.981, 3.0, (1.883, 40.8)),
        (-61.833, 69.97, None),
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
