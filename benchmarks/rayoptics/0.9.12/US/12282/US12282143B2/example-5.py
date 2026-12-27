"""US12282143B2/example-5: zoom lens, 15 elements, 18.527 to 116.723 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d16, d19, d22
    1: (18.527, 4.12, 41.4, 1.0, 30.583, 1.1, 1.0, 22.091),
    2: (116.723, 4.12, None, 30.396, 0.95, 1.338, 13.255, 9.836),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 8.0171659e-05, 0.0, -2.1303258e-06, 0.0, 4.749945e-08, 0.0, -7.9574734e-10, 0.0, 9.3899341e-12, 0.0, -7.4077653e-14, 0.0, 3.6774493e-16, 0.0, -1.032167e-18, 0.0, 1.2443369e-21),
    7: (0.0, 7.0138841e-05, 0.0, -7.4609741e-07, 0.0, -8.2370969e-08, 0.0, 5.9549352e-09, 0.0, -2.0049827e-10, 0.0, 3.9031998e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.5487755e-05, -2.9987842e-05, 1.6331519e-05, -4.0390815e-06, 2.45262e-07, 9.0474396e-08, -1.6990797e-08, -2.4561486e-10, 3.082327e-10, -2.3134737e-11, -7.8892901e-13, 1.6294203e-13, -5.4600529e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.7019851e-05, -1.3689721e-05, 1.0031451e-05, -3.9811195e-06, 8.7565937e-07, -8.8634199e-08, -2.9580578e-09, 2.0443848e-09, -2.8806598e-10, 2.5835578e-11, -1.8608432e-12, 9.7313528e-14, -2.4219019e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 4.2203819e-06, 0.0, -3.1421321e-07, 0.0, 1.003114e-08, 0.0, -9.3045412e-11, 0.0, -1.5955731e-12, 0.0, 4.8000989e-14, 0.0, -4.7782592e-16, 0.0, 2.1666378e-18, 0.0, -3.7696644e-21),
    24: (0.0, 2.330426e-05, 0.0, 2.7550284e-07, 0.0, -1.7949754e-08, 0.0, 6.4665077e-10, 0.0, -1.2430158e-11, 0.0, 1.3717462e-13, 0.0, -8.6390755e-16, 0.0, 2.8656326e-18, 0.0, -3.8585346e-21),
}  # fmt: skip


def rows(d5, d13, d16, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.58712, 1.65, (1.92286, 20.89)),  # 1
        (49.27317, 8.096, (1.59283, 68.63)),
        (1040.97644, 0.11, None),
        (45.13487, 4.968, (1.77535, 50.3)),
        (135.63769, d5, None),  # 5
        (757.62492, 1.2, (1.8061, 40.73)),
        (13.09815, 5.81, None),
        (-25.54522, 0.65, (1.77535, 50.3)),
        (47.41398, 0.12, None),
        (32.08373, 3.667, (1.84666, 23.79)),  # 10
        (-32.08373, 0.677, None),
        (-20.71392, 0.6, (1.88299, 40.78)),
        (-48.84682, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (20.03369, 5.469, (1.497, 81.54)),  # 15
        (-54.66894, d16, None),
        (29.40616, 0.8, (1.91082, 35.25)),
        (14.07211, 6.434, (1.53775, 74.7)),
        (-24.06312, d19, None),
        (-81.91985, 2.049, (1.902, 25.26)),  # 20
        (-20.54862, 0.61, (1.78799, 47.47)),
        (25.11778, d22, None),
        (-157.52451, 5.523, (1.58313, 59.46)),
        (-16.45398, 0.301, None),
        (-22.37453, 0.8, (2.00069, 25.43)),  # 25
        (-88.03892, 3.0, None),
        (96.50442, 4.4, (1.53172, 48.85)),
        (-46.25586, 12.906, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 11.125, None),  # 30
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
