"""US9715091B2/embodiment-7: zoom lens, 31 elements, 6.75 to 189 mm, f/1.55 to 2.3. RayOptics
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
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d19, d26, d33, d35, d58
    1: (6.75, 1.55, 39.17, 2.0, 161.24, 1.55, 2.0, 12.057913),
    2: (35.0, 1.55, 8.93, 74.41, 69.11, 3.67, 19.6, 12.055082),
    3: (189.0, 2.3, 1.67, 108.48, 1.25, 24.34, 32.71, 12.025413),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-187.877, 6.84455e-07, -6.2505e-11, -1.3167e-13),
    28: (-1.07578, 5.78026e-07, -8.77281e-11, 6.2159e-14),
    34: (15.0536, -4.06447e-07, -3.7883e-10, 2.01115e-13),
}  # fmt: skip


def rows(d19, d26, d33, d35, d58):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (367.273, 5.35, (1.7725, 49.6)),  # 1
        (103.63, 48.44, None),
        (-172.586, 4.4, (1.6968, 55.5)),
        (661.258, 0.09, None),
        (252.609, 11.18, (1.80518, 25.4)),  # 5
        (1073.304, 6.46, None),
        (6108.371, 18.99, (1.43387, 95.1)),
        (-186.138, 0.1, None),
        (-4069.943, 4.2, (1.72047, 34.7)),
        (247.894, 18.79, (1.497, 81.5)),  # 10
        (-360.414, 26.25, None),
        (707.021, 19.58, (1.43387, 95.1)),
        (-214.457, 1.58, None),
        (168.148, 4.3, (1.7552, 27.5)),
        (114.254, 0.87, None),  # 15
        (117.649, 28.12, (1.497, 81.5)),
        (-2493.992, 0.08, None),
        (152.682, 14.72, (1.62041, 60.3)),
        (711.234, d19, None),
        (437.403, 2.5, (1.7725, 49.6)),  # 20
        (44.69, 4.02, None),
        (62.673, 9.85, (1.80809, 22.8)),
        (-70.154, 1.5, (1.755, 52.3)),
        (51.48, 7.41, None),
        (-44.364, 1.5, (1.883, 40.8)),  # 25
        (-191.122, d26, None),
        (107.302, 7.68, (1.59282, 68.6)),
        (-111.966, 0.1, None),
        (148.736, 8.09, (1.43875, 94.9)),
        (-82.69, 0.61, None),  # 30
        (-93.102, 1.9, (1.84666, 23.8)),
        (-826.008, 4.39, (1.43875, 94.9)),
        (-112.173, d33, None),
        (215.874, 5.21, (1.59282, 68.6)),
        (-165.358, d35, None),  # 35
        (0.0, 2.67, None),  # 36: stop
        (-65.511, 1.5, (1.6968, 55.5)),
        (27.094, 6.11, (1.80809, 22.8)),
        (55.265, 22.99, None),
        (-102.984, 1.5, (1.7725, 49.6)),  # 40
        (35.101, 10.94, (1.60342, 38)),
        (-29.63, 0.2, None),
        (-31.078, 1.6, (1.816, 46.6)),
        (98.616, 12.85, (1.59551, 39.2)),
        (-47.974, 3.0, None),  # 45
        (-1196.825, 5.47, (1.53172, 48.8)),
        (-74.286, 0.2, None),
        (234.171, 2.0, (1.883, 40.8)),
        (39.291, 10.31, (1.497, 81.5)),
        (-105.835, 0.81, None),  # 50
        (94.775, 9.45, (1.497, 81.5)),
        (-60.453, 2.0, (1.76182, 26.5)),
        (-380.731, 0.2, None),
        (99.287, 9.9, (1.48749, 70.2)),
        (-51.883, 13.04, None),  # 55
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, d58, None),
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
