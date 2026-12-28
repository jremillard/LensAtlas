"""US9402031B2/embodiment-2: zoom lens, 25 elements, 7.05 to 144.55 mm, f/1.96 to 2.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d16, d25, d28
    1: (7.05, 1.96, 37.97, 2.54, 52.94, 4.85),
    2: (144.55, 2.66, 2.18, 57.9, 1.27, 1.16),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    17: (-76.3987, -2.77621e-05, 2.62542e-05, -7.26026e-07, -1.13423e-07, 7.26327e-09, 1.10827e-09, -1.52458e-10, 5.14167e-12, 7.03323e-14, -5.10871e-15),
    22: (1.11886, 9.95598e-06, -1.31685e-05, 1.85904e-07, -1.29506e-07, 4.01663e-09, -5.693e-10, 2.18516e-10, -9.29069e-12, -1.19397e-12, 6.22703e-14),
}  # fmt: skip


def rows(d16, d25, d28):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1194.45, 3.12, (1.7725, 49.6)),  # 1
        (112.481, 13.49, None),
        (-334.782, 2.9, (1.6516, 58.5)),
        (301.055, 1.97, None),
        (441.9, 5.05, (1.5924, 68.3)),  # 5
        (-842.408, 0.15, None),
        (209.957, 2.6, (1.80518, 25.4)),
        (93.895, 0.01, None),
        (94.932, 16.05, (1.43387, 95.1)),
        (-183.219, 13.52, None),  # 10
        (132.762, 10.02, (1.497, 81.5)),
        (-285.489, 0.15, None),
        (100.47, 9.07, (1.497, 81.5)),
        (-2554.965, 0.15, None),
        (68.389, 7.17, (1.5924, 68.3)),  # 15
        (175.995, d16, None),
        (107.958, 1.0, (1.883, 40.8)),
        (14.421, 6.54, None),
        (-296.369, 6.09, (1.80809, 22.8)),
        (-16.279, 0.75, (1.816, 46.6)),  # 20
        (30.719, 0.15, None),
        (22.301, 5.08, (1.56732, 42.8)),
        (-93.933, 1.98, None),
        (-21.871, 0.75, (1.883, 40.8)),
        (-30.039, d25, None),  # 25
        (-23.373, 0.75, (1.816, 46.6)),
        (42.703, 5.6, (1.92286, 21.3)),
        (-458.479, d28, None),
        (0.0, 2.61, None),  # 29: stop
        (-55.114, 3.56, (1.67003, 47.2)),  # 30
        (-26.632, 0.14, None),
        (351.716, 2.93, (1.51823, 58.9)),
        (-80.871, 0.16, None),
        (29.912, 7.86, (1.48749, 70.2)),
        (-55.456, 1.15, (1.883, 40.8)),  # 35
        (160.247, 35.3, None),
        (44.613, 4.71, (1.48749, 70.2)),
        (-111.831, 0.36, None),
        (50.873, 1.0, (1.883, 40.8)),
        (16.238, 5.29, (1.50127, 56.5)),  # 40
        (39.243, 0.5, None),
        (25.828, 8.61, (1.50127, 56.5)),
        (-26.295, 1.0, (1.883, 40.8)),
        (90.978, 2.28, None),
        (37.565, 5.8, (1.51633, 64.1)),  # 45
        (-36.614, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 8.8, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 46, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[45:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
