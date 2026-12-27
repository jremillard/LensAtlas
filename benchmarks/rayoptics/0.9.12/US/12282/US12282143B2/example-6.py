"""US12282143B2/example-6: zoom lens, 15 elements, 18.529 to 116.732 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d7, d13, d19, d22
    1: (18.529, 4.12, 40.5, 1.0, 6.872, 30.26, 1.0, 21.952),
    2: (116.732, 4.12, None, 30.299, 6.972, 0.861, 13.405, 9.547),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.8931144e-05, 0.0, -2.1199829e-06, 0.0, 4.729164e-08, 0.0, -7.9524259e-10, 0.0, 9.3942504e-12, 0.0, -7.4102336e-14, 0.0, 3.6784124e-16, 0.0, -1.0326058e-18, 0.0, 1.2448396e-21),
    7: (0.0, 6.9300123e-05, 0.0, -7.9022377e-07, 0.0, -8.1261473e-08, 0.0, 5.9351594e-09, 0.0, -2.0047075e-10, 0.0, 3.9036191e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.2150478e-05, -3.0186488e-05, 1.6389201e-05, -4.0390994e-06, 2.4476802e-07, 9.0465287e-08, -1.6990786e-08, -2.4535007e-10, 3.0825146e-10, -2.313377e-11, -7.8876387e-13, 1.6292627e-13, -5.4642138e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.357086e-05, -1.4395264e-05, 1.015051e-05, -3.9824681e-06, 8.7498285e-07, -8.8642389e-08, -2.9595041e-09, 2.0443017e-09, -2.8804177e-10, 2.5839493e-11, -1.8603061e-12, 9.7349178e-14, -2.4341379e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 2.287307e-06, 0.0, -2.6637516e-07, 0.0, 9.6010318e-09, 0.0, -9.1422875e-11, 0.0, -1.5864501e-12, 0.0, 4.809532e-14, 0.0, -4.7840484e-16, 0.0, 2.1657809e-18, 0.0, -3.7809399e-21),
    24: (0.0, 2.1427524e-05, 0.0, 2.6606998e-07, 0.0, -1.7368879e-08, 0.0, 6.416082e-10, 0.0, -1.2424929e-11, 0.0, 1.3731515e-13, 0.0, -8.6334243e-16, 0.0, 2.8641723e-18, 0.0, -3.8913441e-21),
}  # fmt: skip


def rows(d5, d7, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.83455, 1.65, (1.92286, 20.89)),  # 1
        (48.85123, 8.175, (1.59283, 68.63)),
        (869.59279, 0.11, None),
        (44.74604, 4.83, (1.77535, 50.3)),
        (122.64546, d5, None),  # 5
        (358.72762, 1.2, (1.8061, 40.73)),
        (12.86095, d7, None),
        (-25.57239, 0.65, (1.77535, 50.3)),
        (49.07971, 0.12, None),
        (32.99201, 3.558, (1.84666, 23.79)),  # 10
        (-32.99201, 0.493, None),
        (-23.29825, 0.6, (1.88299, 40.78)),
        (-61.63302, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (19.7892, 4.199, (1.497, 81.54)),  # 15
        (-47.18823, 1.732, None),
        (30.34052, 0.875, (1.91082, 35.25)),
        (13.54077, 6.61, (1.53775, 74.7)),
        (-24.18064, d19, None),
        (-75.26664, 1.996, (1.902, 25.26)),  # 20
        (-18.60929, 0.61, (1.78799, 47.47)),
        (25.05977, d22, None),
        (-208.31689, 5.8, (1.58313, 59.46)),
        (-16.2441, 0.3, None),
        (-21.07268, 0.8, (2.00069, 25.43)),  # 25
        (-73.74887, 2.546, None),
        (108.00221, 4.313, (1.53172, 48.85)),
        (-45.35016, 12.906, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 11.65, None),  # 30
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
