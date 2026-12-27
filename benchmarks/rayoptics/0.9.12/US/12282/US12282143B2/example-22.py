"""US12282143B2/example-22: zoom lens, 19 elements, 28.85 to 97.02 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d16, d22, d27
    1: (28.85, 4.12, 43.4, 1.16, 39.58, 0.99, 38.45),
    2: (97.02, 4.12, None, 39.75, 1.0, 25.03, 14.42),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.9105922e-06, -2.7374219e-09, -2.4939677e-12, 1.4006114e-14, -6.0588028e-18, -1.0173423e-21, 7.1636748e-25, -5.9330575e-26, 7.5562097e-29),
    9: (0.0, -3.5137158e-06, 8.6740701e-09, -1.252379e-10, 4.6853629e-13, 3.7616364e-16, -8.9337014e-18, -9.8599327e-22, 1.7321473e-22, -3.6399938e-25),
    18: (0.0, -2.4750853e-06, 5.628251e-09, -9.8755519e-12, -5.2168534e-15, 1.0392556e-16, 4.7556636e-20, -1.7001407e-21, 4.8780952e-25, -5.0362526e-27),
    19: (0.0, 6.6150776e-06, 5.1179827e-09, -7.5456182e-12, 2.2653446e-14, 6.0500031e-18, -2.4737928e-19, -2.272858e-22, -1.3497189e-24, -2.9990371e-27),
    28: (0.0, -4.7419349e-07, 4.1381611e-09, 1.4592208e-12, 3.2839904e-14, -1.6870532e-17, 4.6918185e-20, -3.0037315e-22, 1.6936167e-25, -3.5258134e-28),
    29: (0.0, 1.0708146e-06, 1.3459975e-09, 7.7384175e-12, -7.5576909e-16, 4.0855876e-17, 2.1173742e-25, -1.5972846e-26, -4.8588604e-25, 7.2939154e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-288.6755, 3.0993, (1.85883, 30)),  # 1
        (192.4257, 13.1128, (1.595, 67.84)),
        (-172.9737, 0.0313, None),
        (139.3434, 5.7563, (1.8485, 43.79)),
        (495.1446, 0.0309, None),  # 5
        (75.087, 5.4183, (1.816, 46.67)),
        (122.8257, d7, None),
        (222.5455, 2.5004, (1.85135, 40.1)),
        (20.858, 13.6736, None),
        (-25.6636, 1.7861, (1.6956, 59.05)),  # 10
        (771.3429, 0.4244, None),
        (-499.3605, 3.3324, (1.72, 43.61)),
        (-46.028, 1.5106, (1.52841, 76.45)),
        (100.5286, 0.1117, None),
        (78.7227, 5.1684, (1.59551, 39.21)),  # 15
        (-49.3322, d16, None),
        (0.0, 1.5755, None),  # 17: stop
        (40.4615, 6.4477, (1.4971, 81.56)),
        (-83.9524, 3.7596, None),
        (71.1443, 1.3502, (1.9165, 31.6)),  # 20
        (31.613, 11.682, (1.497, 81.61)),
        (-37.851, d22, None),
        (-93.2446, 1.0001, (1.62846, 59.17)),
        (18.7026, 5.8797, (1.60342, 38.03)),
        (-57.1981, 0.0309, None),  # 25
        (-92.0407, 1.0004, (1.6956, 59.05)),
        (52.3595, d27, None),
        (-84.8965, 4.925, (1.58313, 59.38)),
        (-39.4567, 0.0364, None),
        (113.1495, 10.7004, (1.53775, 74.7)),  # 30
        (-31.5023, 0.4091, None),
        (-30.3126, 1.8, (1.911, 35.22)),
        (101.9687, 0.3495, None),
        (84.2051, 12.1145, (1.53775, 74.7)),
        (-39.4016, 13.7468, None),  # 35
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 33.8284, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
