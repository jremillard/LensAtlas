"""US8004585B2/embodiment-21: zoom lens, 19 elements, 12.4 to 57.998 mm, f/3.52 to 5.79. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d21, d31
    1: (12.3998, 3.51704, 44.3687, 0.3052, 12.1104, 2.4896, 5.4594, 14.9659),
    2: (26.8163, 4.95475, None, 12.6295, 5.3002, 3.8216, 1.0309, 25.423053),
    3: (57.9982, 5.78611, None, 25.7437, 1.1, 4.2216, 0.7, 35.494658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -8.51215e-05, 0.0, 0.0, 0.0),
    16: (0.0, -6.08697e-05, -1.29115e-07, 1.22762e-08, -2.78378e-10),
    22: (1.81114, -8.25524e-05, -2.20802e-07, -3.61059e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (201.8355, 1.2, (1.84666, 23.8)),  # 1
        (66.6146, 0.01, (1.56732, 42.8)),
        (66.6146, 4.9316, (1.62299, 58.1)),
        (-249.7859, 0.1, None),
        (34.411, 4.2839, (1.72916, 54.7)),  # 5
        (80.1385, d6, None),
        (35.0, 0.7, (1.883, 40.8)),
        (8.7033, 5.2518, None),
        (-23.4837, 0.7, (1.883, 40.8)),
        (33.3819, 0.1, None),  # 10
        (18.8181, 3.4793, (1.84666, 23.8)),
        (-19.4451, 0.3982, None),
        (-14.8246, 0.7, (1.8061, 40.7)),
        (-147.3588, d14, None),
        (111.2919, 1.5, (1.66547, 55.2)),  # 15
        (-31.2318, d16, None),
        (0.0, 1.5, None),  # 17: stop
        (11.7129, 2.9037, (1.84666, 23.8)),
        (8.0867, 0.01, (1.56732, 42.8)),
        (8.0867, 1.5714, (1.51805, 55.3)),  # 20
        (13.4963, d21, None),
        (16.956, 3.2677, (1.60602, 57.4)),
        (-26.9434, 0.2, None),
        (32.2938, 0.7, (1.84666, 23.8)),
        (11.9158, 0.01, (1.56732, 42.8)),  # 25
        (11.9158, 5.6497, (1.60328, 61.3)),
        (-9.8943, 0.01, (1.56732, 42.8)),
        (-9.8943, 0.7, (1.7725, 49.6)),
        (19.1034, 4.48, None),
        (35.0604, 2.0276, (1.84666, 23.8)),  # 30
        (-284.6979, d31, None),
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
