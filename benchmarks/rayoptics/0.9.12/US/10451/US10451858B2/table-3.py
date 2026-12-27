"""US10451858B2/table-3: zoom lens, 13 elements, 10.3 to 48.519 mm, f/3.53 to 5.72. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d20, d22, d24
    1: (10.3, 3.53, 39.75617, 1.80638, 18.74841, 5.83635, 1.5, 4.84649, 13.3009),
    2: (32.0, 5.0, None, 15.6357, 4.51318, 4.7397, 3.72584, 16.06454, 13.300702),
    3: (48.51858, 5.72, None, 22.37678, 2.11693, 5.51292, 3.97118, 21.58766, 13.30067),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.09316e-05, -8.10797e-07, 2.75349e-08, -4.70299e-10, 2.6288e-12),
    12: (0.0, -4.37334e-05, 3.04727e-07, -6.38106e-09, 0.0, 0.0),
    20: (0.0, 2.2874e-05, -3.19205e-07, -1.46715e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (270.7698, 1.6, (1.84666, 23.8)),  # 1
        (63.2289, 4.7857, (1.58913, 61.22)),
        (-180.7756, 0.1, None),
        (38.2772, 3.3872, (1.6968, 55.52)),
        (162.5542, d5, None),  # 5
        (222.4687, 0.9, (1.72916, 54.61)),
        (8.6817, 5.3065, None),
        (-19.5238, 0.9, (1.6968, 55.52)),
        (33.5766, 0.1038, None),
        (19.7682, 2.5354, (1.84666, 23.8)),  # 10
        (434.357, d11, None),
        (26.1871, 1.7281, (1.58887, 61.13)),
        (-76.6701, d13, None),
        (0.0, 1.7051, None),  # 14: stop
        (16.6153, 0.9002, (1.834, 37.18)),  # 15
        (9.9827, 2.6157, (1.49782, 82.57)),
        (-36.7432, 1.5, None),
        (16.2913, 2.2592, (1.51823, 58.82)),
        (-17.2434, 0.9, (1.85108, 40.12)),
        (-31.3248, d20, None),  # 20
        (28.0868, 0.9, (1.90265, 35.72)),
        (9.2493, d22, None),
        (-37.3758, 2.2, (1.61772, 49.81)),
        (-18.1325, d24, None),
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
