"""US12282143B2/example-35: zoom lens, 18 elements, 28.85 to 97.02 mm, f/4.12. RayOptics 0.9.12.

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
    1: (28.85, 4.12, 44.8, 1.03, 39.87, 0.94, 33.7),
    2: (97.02, 4.12, None, 39.9, 1.0, 22.47, 12.17),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.6238186e-06, -2.6902187e-09, -2.4891551e-12, 1.4210955e-14, -6.128586e-18, -1.0410752e-21, 7.1229528e-25, -5.9329853e-26, 7.556951e-29),
    9: (0.0, -3.2581457e-06, 8.4658556e-09, -1.2453081e-10, 4.6838364e-13, 3.7623065e-16, -8.93378e-18, -1.024464e-21, 1.7315864e-22, -3.6410624e-25),
    17: (0.0, -2.9685464e-06, 5.597827e-09, -9.8075091e-12, -5.2859576e-15, 1.059572e-16, 4.7557121e-20, -1.6647888e-21, 5.3031301e-25, -5.0375558e-27),
    18: (0.0, 6.3148546e-06, 5.1515174e-09, -7.6547068e-12, 2.2960901e-14, 5.3051178e-18, -2.2556147e-19, -2.6743281e-22, -1.357627e-24, -3.0189082e-27),
    27: (0.0, 5.3910019e-07, 4.1632178e-09, 1.2874865e-12, 3.216923e-14, -1.7267888e-17, 4.693328e-20, -2.8787403e-22, 1.6940023e-25, -3.5734772e-28),
    28: (0.0, 1.2439587e-06, 1.3479319e-09, 8.0114823e-12, -5.5181798e-16, 4.0247903e-17, 1.6524292e-24, -8.055836e-27, -4.922372e-25, 7.5789175e-29),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-381.601, 3.1, (1.85883, 30)),  # 1
        (156.1124, 13.0879, (1.5941, 60.47)),
        (-185.153, 0.0291, None),
        (138.3399, 4.1044, (1.8485, 43.79)),
        (260.2985, 0.0308, None),  # 5
        (78.6447, 6.4211, (1.8485, 43.79)),
        (155.6834, d7, None),
        (308.9322, 2.533, (1.88299, 40.78)),
        (21.774, 15.0822, None),
        (-23.6993, 2.4998, (1.55032, 75.5)),  # 10
        (-333.7188, 0.9521, None),
        (-90.6046, 1.5009, (1.4139, 100.82)),
        (115.4576, 0.0788, None),
        (92.2633, 5.3312, (1.58144, 40.98)),
        (-39.4154, d15, None),  # 15
        (0.0, 1.0992, None),  # 16: stop
        (38.4697, 6.579, (1.4971, 81.56)),
        (-82.8098, 3.6653, None),
        (67.9763, 1.3491, (1.9165, 31.6)),
        (30.6141, 10.9513, (1.497, 81.61)),  # 20
        (-39.015, d21, None),
        (-71.3206, 1.001, (1.6567, 62.28)),
        (23.0215, 5.1156, (1.5927, 35.27)),
        (-47.0434, 0.0291, None),
        (-83.5941, 0.9991, (1.6956, 59.05)),  # 25
        (54.202, d26, None),
        (-141.892, 5.1137, (1.58313, 59.38)),
        (-42.6802, 0.0291, None),
        (267.1454, 10.1653, (1.43875, 94.66)),
        (-28.7118, 0.7811, None),  # 30
        (-27.1661, 1.8, (1.8061, 33.27)),
        (537.41, 0.5625, None),
        (165.2411, 11.0821, (1.497, 81.61)),
        (-37.0356, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.05)),  # 35
        (0.0, 41.0169, None),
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
