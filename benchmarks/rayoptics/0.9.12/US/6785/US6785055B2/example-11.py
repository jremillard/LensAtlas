"""Zoom lens, 11 elements, 44 to 32.5 mm, f/2.95 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d13, d19, d27
    1: (13.0, 3.0, 25.0, 18.2, 10.0, 0.552723),
    2: (15.683, 9.356, 15.96, 23.2, 5.0, 0.553189),
    3: (24.208, 9.229, 7.563, 27.2, 1.0, 0.553051),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.7, 2.453e-06, 3.2006e-09, -4.3579e-13),
}  # fmt: skip


def rows(d2, d6, d8, d13, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (70.205, 4.0, 1.5251),  # 1
        (22.403, d2, None),
        (-40.685, 1.8, 1.71736),
        (83.082, 1.8, None),
        (96.998, 8.5, 1.7725),  # 5
        (-47.067, d6, None),
        (53.655, 5.2, 1.805),
        (-670.758, d8, None),
        (9149.131, 1.4, 1.62041),
        (24.351, 1.8, None),  # 10
        (0.0, 0.3, None),
        (29.176, 2.8, 1.80518),
        (66.529, d13, None),
        (-122.854, 6.7, 1.497),
        (-26.507, 1.2, None),  # 15
        (-26.625, 1.9, 1.71736),
        (151.055, 3.0, None),
        (-1224.56, 7.0, 1.497),
        (-36.846, d19, None),
        (154.012, 7.0, 1.497),  # 20
        (-71.853, 0.2, None),
        (55.199, 6.0, 1.497),
        (471.091, 27.2, None),
        (0.0, 26.0, 1.5168),
        (0.0, 5.0, None),  # 25
        (0.0, 3.0, 1.50847),
        (0.0, d27, None),  # 27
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
