"""US12282143B2/example-29: zoom lens, 18 elements, 28.85 to 97.04 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d26
    1: (28.85, 4.12, 43.5, 1.03, 39.49, 0.64, 44.76),
    2: (97.04, 4.12, None, 39.94, 0.58, 23.22, 22.19),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 4.0066303e-06, -2.7426092e-09, -2.2498492e-12, 1.3680539e-14, -6.9333908e-18, -1.0240543e-21, 7.3083138e-25, -5.9329246e-26, 7.5582697e-29),
    9: (0.0, -3.8601314e-06, 8.9236099e-09, -1.2427852e-10, 4.8172929e-13, 3.7628723e-16, -8.9338651e-18, -9.6563875e-22, 1.7323249e-22, -3.6392841e-25),
    17: (0.0, -2.3261656e-06, 5.5980283e-09, -9.8287358e-12, -4.759705e-15, 1.0326977e-16, 4.7632737e-20, -1.5870782e-21, 5.8437469e-25, -5.0288464e-27),
    18: (0.0, 6.6702798e-06, 5.1111391e-09, -7.9170169e-12, 2.3064672e-14, 2.3103561e-18, -1.6867155e-19, -3.2441779e-22, -1.4388393e-24, -3.0005615e-27),
    27: (0.0, 2.1856563e-07, 4.0249085e-09, 1.7058595e-12, 3.1641579e-14, -2.4166797e-17, 4.6807257e-20, -2.6396154e-22, 1.6966148e-25, -3.5616388e-28),
    28: (0.0, 2.0172484e-06, 1.5845455e-09, 8.1897822e-12, -1.8923391e-15, 4.5754153e-17, -7.7236034e-23, -2.2793261e-26, -4.7682739e-25, 6.8637194e-29),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-272.3724, 3.0991, (1.85883, 30)),  # 1
        (165.9447, 11.4173, (1.5995, 65.57)),
        (-251.922, 0.0304, None),
        (318.0754, 6.7109, (1.8485, 43.79)),
        (-371.9043, 0.0291, None),  # 5
        (73.5274, 6.9867, (1.755, 52.34)),
        (152.1141, d7, None),
        (436.3199, 2.5002, (1.85135, 40.1)),
        (20.8393, 14.9464, None),
        (-23.0585, 3.0009, (1.6956, 59.05)),  # 10
        (547.1608, 1.6583, None),
        (174.9173, 5.2867, (1.5927, 35.27)),
        (-32.0579, 0.0291, None),
        (-91.6206, 1.4992, (1.43875, 89.42)),
        (-134.4573, d15, None),  # 15
        (0.0, 0.9991, None),  # 16: stop
        (40.7962, 6.7101, (1.4971, 81.56)),
        (-82.0032, 3.6714, None),
        (65.266, 3.0007, (1.9165, 31.6)),
        (29.8389, 11.2816, (1.497, 81.61)),  # 20
        (-37.6003, d21, None),
        (-79.9103, 1.171, (1.6516, 58.62)),
        (22.1277, 4.7369, (1.61293, 36.96)),
        (-62.8277, 0.031, None),
        (-245.5703, 1.0007, (1.6968, 55.53)),  # 25
        (44.9924, d26, None),
        (-53.4151, 4.5912, (1.43876, 76.45)),
        (-29.3302, 0.0291, None),
        (86.2319, 13.5236, (1.61555, 45.56)),
        (-27.2638, 1.7991, (1.90187, 31.04)),  # 30
        (103.1622, 0.0299, None),
        (64.5608, 10.4473, (1.43874, 88.79)),
        (-51.3995, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 26.9909, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
