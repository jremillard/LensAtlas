"""US12282143B2/example-7: zoom lens, 15 elements, 18.53 to 116.736 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d9, d13, d19, d22
    1: (18.53, 4.12, 41.6, 1.0, 0.8, 31.355, 1.0, 22.218),
    2: (116.736, 4.12, None, 31.074, 1.146, 0.934, 13.545, 9.673),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.5840671e-05, 0.0, -2.1152786e-06, 0.0, 4.6906281e-08, 0.0, -7.9104566e-10, 0.0, 9.3749977e-12, 0.0, -7.4057936e-14, 0.0, 3.6772692e-16, 0.0, -1.0323341e-18, 0.0, 1.2450431e-21),
    7: (0.0, 6.9737698e-05, 0.0, -7.1911413e-07, 0.0, -8.462112e-08, 0.0, 5.9958637e-09, 0.0, -2.0106428e-10, 0.0, 3.9058884e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.3700532e-05, -2.9806094e-05, 1.6295184e-05, -4.0424587e-06, 2.4484977e-07, 9.069744e-08, -1.6998356e-08, -2.4596232e-10, 3.0819942e-10, -2.3133049e-11, -7.8939148e-13, 1.6288555e-13, -5.4492724e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.1978465e-05, -1.3272254e-05, 9.9536454e-06, -3.9828404e-06, 8.7537977e-07, -8.8452606e-08, -2.9616688e-09, 2.04403e-09, -2.8809614e-10, 2.5826107e-11, -1.8605131e-12, 9.737092e-14, -2.4208538e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 9.92291e-06, 0.0, -4.2882833e-07, 0.0, 1.1596158e-08, 0.0, -9.5701754e-11, 0.0, -1.6112615e-12, 0.0, 4.7905953e-14, 0.0, -4.7733014e-16, 0.0, 2.1810041e-18, 0.0, -3.8063128e-21),
    24: (0.0, 2.5834706e-05, 0.0, 2.3650875e-07, 0.0, -1.7974732e-08, 0.0, 6.5569777e-10, 0.0, -1.2480255e-11, 0.0, 1.3727075e-13, 0.0, -8.6410135e-16, 0.0, 2.8599777e-18, 0.0, -3.7837083e-21),
}  # fmt: skip


def rows(d5, d9, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.2948, 1.65, (1.92286, 20.89)),  # 1
        (51.02215, 7.97, (1.59283, 68.63)),
        (1695.72138, 0.11, None),
        (46.5041, 4.724, (1.77535, 50.3)),
        (131.01606, d5, None),  # 5
        (282.30339, 1.2, (1.8061, 40.73)),
        (13.49101, 5.618, None),
        (-26.19086, 0.65, (1.77535, 50.3)),
        (64.95229, d9, None),
        (38.37452, 3.217, (1.85896, 22.73)),  # 10
        (-38.37452, 0.359, None),
        (-28.28842, 0.6, (1.88299, 40.78)),
        (-134.15651, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (18.25373, 5.481, (1.497, 81.54)),  # 15
        (-59.21189, 0.934, None),
        (26.67867, 0.8, (1.91082, 35.25)),
        (12.51044, 6.865, (1.53775, 74.7)),
        (-27.23035, d19, None),
        (-81.51771, 2.042, (1.902, 25.26)),  # 20
        (-18.45794, 0.61, (1.78799, 47.47)),
        (24.05135, d22, None),
        (-208.33315, 5.8, (1.58313, 59.46)),
        (-16.51891, 0.3, None),
        (-21.80783, 0.8, (2.00069, 25.43)),  # 25
        (-81.12206, 1.74, None),
        (77.91717, 4.4, (1.53172, 48.85)),
        (-51.57085, 12.906, None),
        (0.0, 2.85, (1.51633, 64.14)),
        (0.0, 10.835, None),  # 30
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
