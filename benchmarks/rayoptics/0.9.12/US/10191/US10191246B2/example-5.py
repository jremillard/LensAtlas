"""US10191246B2/example-5: zoom lens, 16 elements, 32.5 to 61.43 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d9, d11, d21, d25, d30
    1: (32.5, 4.12, 0.6, 9.23, 13.52, 1.9, 1.07, 0.000808),
    2: (44.69, 4.12, 8.34, 8.26, 6.74, 3.27, 9.69, 0.014334),
    3: (61.43, 4.12, 20.79, 7.42, 1.78, 4.72, 17.35, 0.009076),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (-0.3196846, -2.4285175e-07, -1.5042719e-06, 2.5825715e-07, -3.8567287e-09, -3.8647591e-09, 3.6456382e-10, 3.3739748e-12, -1.4857781e-12, 4.0698937e-16, 3.4080141e-15, 1.5107046e-16, -1.9218734e-17, 4.2171193e-19),
    15: (-5.9177377, -3.0801057e-05, -6.1529002e-06, 1.0319654e-06, 7.5278648e-08, -3.3404744e-08, 1.473389e-09, 3.7129886e-10, -2.365569e-11, -6.0945343e-12, 1.0446855e-12, -7.2629039e-14, 2.7044627e-15, -4.7512983e-17),
    16: (-6.000009, 5.5824147e-06, -5.6670822e-06, 7.0376381e-07, 2.2673817e-07, -6.0972509e-08, 4.279593e-09, 2.0064779e-10, -2.8538145e-11, -1.7376139e-13, -1.7549799e-13, 4.8123649e-14, -3.237885e-15, 6.969397e-17),
    22: (-3.1438898, 1.9661972e-05, -3.3734769e-07, -3.0841786e-07, 1.2727396e-07, -2.1357159e-08, 2.169007e-09, -1.2888661e-10, -1.9716045e-13, 8.1180808e-13, -6.2744662e-14, 1.496454e-15, 2.432723e-17, -1.2280738e-18),
    23: (-0.15200678, 2.4379562e-05, -1.6718058e-06, 2.0028145e-07, 7.0378998e-09, -3.2488253e-09, 3.2416235e-10, 4.8145771e-12, -4.0743293e-12, 2.8971612e-13, -6.177173e-15, 1.0134753e-15, -1.1874785e-16, 3.528606e-18),
}  # fmt: skip


def rows(d3, d9, d11, d21, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.7754, 1.7, (1.85896, 22.73)),  # 1
        (52.0478, 7.4642, (1.83481, 42.72)),
        (188.1509, d3, None),
        (89.5547, 1.35, (1.95375, 32.32)),
        (20.6803, 0.491, (1.63351, 23.63)),  # 5
        (19.0808, 10.4897, None),
        (-90.8178, 1.211, (1.497, 81.61)),
        (28.9712, 6.3958, (1.85478, 24.8)),
        (-358.8867, d9, None),
        (-38.3379, 1.1991, (1.70154, 41.15)),  # 10
        (-89.4971, d11, None),
        (22.558, 6.0687, (1.43875, 94.66)),
        (-45.9389, 1.9003, None),
        (0.0, 3.7883, None),  # 14: stop
        (-246.0773, 1.9509, (1.73077, 40.51)),  # 15
        (490.8369, 2.1732, None),
        (0.0, 1.3004, (1.6398, 34.57)),
        (47.8031, 3.5803, None),
        (51.0576, 1.4104, (1.5168, 64.2)),
        (22.9372, 8.7164, (1.497, 81.54)),  # 20
        (-20.6845, d21, None),
        (136.0368, 4.1318, (1.58313, 59.38)),
        (46.3244, 12.5596, None),
        (-16.4687, 1.2001, (1.80809, 22.76)),
        (-23.83, d25, None),  # 25
        (-61.9961, 5.3734, (1.95375, 32.32)),
        (-34.7463, 1.52, (1.51742, 52.43)),
        (-47.7612, 26.4841, None),
        (0.0, 3.25, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
