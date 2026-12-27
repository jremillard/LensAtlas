"""US12282143B2/example-15: zoom lens, 15 elements, 18.529 to 116.731 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (18.529, 4.12, 40.8, 1.0, 30.77, 1.0, 21.421),
    2: (116.731, 4.12, None, 30.833, 0.937, 13.049, 9.372),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.9772496e-05, 0.0, -2.1253716e-06, 0.0, 4.7506601e-08, 0.0, -7.9733686e-10, 0.0, 9.3989378e-12, 0.0, -7.4048472e-14, 0.0, 3.6767614e-16, 0.0, -1.0345144e-18, 0.0, 1.2532227e-21),
    7: (0.0, 6.6385496e-05, 0.0, -7.687954e-07, 0.0, -8.2925789e-08, 0.0, 5.9773328e-09, 0.0, -2.0094013e-10, 0.0, 3.9054011e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.5230082e-05, -3.0481192e-05, 1.6392025e-05, -4.0369333e-06, 2.4514965e-07, 9.0426206e-08, -1.69943e-08, -2.4561605e-10, 3.0826098e-10, -2.3133052e-11, -7.8804007e-13, 1.6295742e-13, -5.47273e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.6955542e-05, -1.4432683e-05, 1.0147164e-05, -3.9828217e-06, 8.7510654e-07, -8.8685965e-08, -2.9557479e-09, 2.0445965e-09, -2.8807392e-10, 2.5838989e-11, -1.8604303e-12, 9.7344955e-14, -2.4339439e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 4.3135816e-06, 0.0, -3.4658732e-07, 0.0, 1.0535012e-08, 0.0, -9.4323318e-11, 0.0, -1.5910026e-12, 0.0, 4.8071188e-14, 0.0, -4.7810582e-16, 0.0, 2.1677455e-18, 0.0, -3.7745746e-21),
    24: (0.0, 2.2878085e-05, 0.0, 2.2525586e-07, 0.0, -1.7257116e-08, 0.0, 6.4345036e-10, 0.0, -1.2428012e-11, 0.0, 1.3728693e-13, 0.0, -8.6381316e-16, 0.0, 2.8637086e-18, 0.0, -3.8581833e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.33715, 1.65, (1.92119, 23.96)),  # 1
        (45.82397, 8.445, (1.59283, 68.63)),
        (598.30976, 0.11, None),
        (44.64097, 5.162, (1.72916, 54.68)),
        (145.18378, d5, None),  # 5
        (959.69233, 1.2, (1.8061, 40.73)),
        (12.73504, 5.753, None),
        (-26.37021, 0.65, (1.77535, 50.3)),
        (50.99436, 0.12, None),
        (32.25497, 3.652, (1.84666, 23.79)),  # 10
        (-32.25497, 0.654, None),
        (-21.02734, 0.6, (1.88299, 40.78)),
        (-49.56937, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (19.78677, 4.263, (1.497, 81.54)),  # 15
        (-50.08028, 1.584, None),
        (29.37238, 0.799, (1.91082, 35.25)),
        (13.4804, 6.662, (1.53775, 74.7)),
        (-23.8374, d19, None),
        (-76.15008, 1.995, (1.902, 25.26)),  # 20
        (-18.6552, 0.61, (1.78799, 47.47)),
        (24.21639, d22, None),
        (-208.34181, 5.602, (1.58313, 59.46)),
        (-16.64448, 0.3, None),
        (-22.22627, 0.8, (2.00069, 25.43)),  # 25
        (-80.25361, 3.0, None),
        (114.56813, 4.26, (1.53172, 48.85)),
        (-44.97542, 12.906, None),
        (0.0, 2.85, (1.51633, 64.14)),
        (0.0, 11.194, None),  # 30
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
