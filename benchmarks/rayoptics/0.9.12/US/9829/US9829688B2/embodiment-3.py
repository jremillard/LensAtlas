"""Zoom lens, 7 elements, 3.732 to 10.543 mm, f/3 to 6.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d8, d15, d17
    1: (0.6963, 8.4422, 1.6895, 5.161),
    2: (0.5579, 4.6489, 9.1949, 1.592),
    3: (0.5697, 0.5719, 1.5276, 13.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.007638483, -0.00099045, 9.43935e-05, -4.1904e-06),
    7: (0.0, -0.00478221, 0.000533846, -4.8449e-05, 1.9457e-06),
    10: (0.0, -0.00144115, -7.0045e-05, 1.07311e-05, -6.4522e-07),
    11: (0.0, 0.001470065, -8.2365e-05, 1.13419e-05, -4.2666e-07),
    15: (0.0, -0.00021883, 5.01641e-05, 1.34483e-05, 0.0),
    16: (0.0, 0.000554136, -0.00017094, 9.5469e-06, 4.02515e-08),
    17: (0.0, 0.000482469, -0.00014512, 3.13911e-06, 1.47088e-07),
}  # fmt: skip


def rows(d6, d8, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.837, 0.3, 1.883),  # 1
        (5.719, 1.037, None),
        (0.0, 4.2, 1.8348),
        (0.0, 0.463, None),
        (-6.429, 0.399, 1.5253),  # 5
        (7.89, d6, None),
        (5.694, 0.883, 1.7144),
        (46.47, d8, None),
        (0.0, 0.297, None),
        (9.572, 3.491, 1.4875),  # 10
        (-5.952, 0.096, None),
        (5.372, 2.263, 1.497),
        (-8.893, 0.088, None),
        (47.477, 0.436, 1.9036),
        (3.767, d15, None),  # 15
        (16.637, 1.505, 1.5253),
        (41.987, d17, None),  # 17
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
