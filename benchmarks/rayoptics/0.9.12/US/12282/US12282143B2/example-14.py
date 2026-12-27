"""US12282143B2/example-14: zoom lens, 15 elements, 18.527 to 116.721 mm, f/4.12. RayOptics 0.9.12.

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
    1: (18.527, 4.12, 41.2, 1.0, 31.038, 1.0, 21.309),
    2: (116.721, 4.12, None, 31.102, 0.936, 12.965, 9.344),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.9386538e-05, 0.0, -2.1073221e-06, 0.0, 4.6997647e-08, 0.0, -7.9255241e-10, 0.0, 9.3842808e-12, 0.0, -7.4089404e-14, 0.0, 3.6789209e-16, 0.0, -1.0336112e-18, 0.0, 1.2488535e-21),
    7: (0.0, 6.8561827e-05, 0.0, -7.958208e-07, 0.0, -8.032797e-08, 0.0, 5.9055717e-09, 0.0, -2.0009976e-10, 0.0, 3.9018877e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.7556212e-05, -3.0782754e-05, 1.6379055e-05, -4.0323596e-06, 2.4519942e-07, 9.0427367e-08, -1.69944e-08, -2.4560553e-10, 3.0826528e-10, -2.3133481e-11, -7.8855687e-13, 1.6290597e-13, -5.4627855e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 6.1180727e-05, -1.4803179e-05, 1.0162748e-05, -3.9816208e-06, 8.7505342e-07, -8.8619546e-08, -2.9573147e-09, 2.0444308e-09, -2.8808444e-10, 2.5833416e-11, -1.8603331e-12, 9.7366606e-14, -2.4311427e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 1.0987082e-05, 0.0, -3.9998641e-07, 0.0, 1.1039903e-08, 0.0, -9.1730875e-11, 0.0, -1.6336759e-12, 0.0, 4.8007539e-14, 0.0, -4.788763e-16, 0.0, 2.2015926e-18, 0.0, -3.9150348e-21),
    24: (0.0, 2.5333918e-05, 0.0, 2.1037868e-07, 0.0, -1.7328894e-08, 0.0, 6.4870905e-10, 0.0, -1.2463385e-11, 0.0, 1.3727935e-13, 0.0, -8.6350172e-16, 0.0, 2.863949e-18, 0.0, -3.851425e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.33712, 1.65, (1.92286, 20.89)),  # 1
        (49.71536, 8.664, (1.5186, 69.89)),
        (-921.27364, 0.11, None),
        (45.25112, 5.065, (1.8485, 43.79)),
        (144.62698, d5, None),  # 5
        (777.28503, 1.2, (1.8061, 40.73)),
        (12.96615, 5.688, None),
        (-26.07784, 0.65, (1.77535, 50.3)),
        (52.34692, 0.12, None),
        (32.6016, 3.622, (1.84666, 23.79)),  # 10
        (-32.6016, 0.651, None),
        (-21.20883, 0.6, (1.88299, 40.78)),
        (-50.80434, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (20.22473, 4.498, (1.497, 81.54)),  # 15
        (-50.98325, 1.855, None),
        (30.95186, 0.8, (1.91082, 35.25)),
        (14.20108, 6.471, (1.53775, 74.7)),
        (-23.14796, d19, None),
        (-89.41122, 2.101, (1.902, 25.26)),  # 20
        (-20.12039, 0.61, (1.78799, 47.47)),
        (24.14764, d22, None),
        (-208.33387, 5.666, (1.58313, 59.46)),
        (-16.26785, 0.632, None),
        (-19.82271, 0.8, (2.00069, 25.43)),  # 25
        (-68.41987, 2.996, None),
        (123.42599, 4.4, (1.53172, 48.85)),
        (-41.05602, 12.906, None),
        (0.0, 2.85, (1.51633, 64.14)),
        (0.0, 10.111, None),  # 30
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
