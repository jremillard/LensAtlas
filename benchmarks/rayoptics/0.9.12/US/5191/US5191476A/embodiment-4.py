"""Zoom lens, 14 elements, 35.998 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d26
    1: (3.1834, 17.2968, 19.5385, 39.439872),
    2: (14.9955, 9.2013, 17.1105, 48.891131),
    3: (26.3132, 1.7712, 17.1911, 55.213425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.906e-06, -8.437e-09, 4.965e-12, 1.173e-15),
    25: (0.0, -4.476e-06, 3.836e-09, -8.606e-12, 4.804e-14),
}  # fmt: skip


def rows(d5, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (78.455, 2.5, 1.86074),  # 1
        (50.684, 10.4, 1.5168),
        (274.933, 0.1, None),
        (48.154, 8.6, 1.62041),
        (236.584, d5, None),  # 5
        (-373.729, 2.0, 1.6968),
        (18.407, 6.5, None),
        (-60.903, 3.0, 1.6727),
        (-32.675, 2.3, None),
        (-22.15, 1.5, 1.79668),  # 10
        (218.114, 0.1, None),
        (63.247, 6.0, 1.69911),
        (-23.317, 1.0, None),
        (-22.268, 1.5, 1.84042),
        (-62.995, d15, None),  # 15
        (83.773, 4.5, 1.5168),
        (-78.375, 0.2, None),
        (40.598, 11.0, 1.51823),
        (-29.038, 2.0, 1.86074),
        (-106.992, d20, None),  # 20
        (65.783, 5.0, 1.79631),
        (-79.123, 0.1, None),
        (65.913, 4.0, 1.51823),
        (-71.555, 3.5, None),
        (-38.601, 2.0, 1.90265),  # 25
        (90.587, d26, None),  # 26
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
