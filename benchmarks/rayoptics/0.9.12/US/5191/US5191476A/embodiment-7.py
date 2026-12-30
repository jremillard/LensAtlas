"""Zoom lens, 14 elements, 36.026 to 102 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d25
    1: (1.2462, 17.3928, 17.5468, 42.017269),
    2: (13.7753, 9.6906, 14.827, 51.298872),
    3: (25.4376, 2.4544, 14.952, 57.549001),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.906e-06, -8.111e-09, 6.722e-12, 9.364e-15),
    24: (0.0, -4.402e-06, 1.305e-08, -8.806e-11, 2.411e-13),
}  # fmt: skip


def rows(d5, d14, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (83.33, 2.5, 1.86074),  # 1
        (52.865, 9.5, 1.5168),
        (330.123, 0.1, None),
        (48.84, 8.3, 1.62041),
        (259.399, d5, None),  # 5
        (-391.079, 2.0, 1.6968),
        (19.684, 7.5, None),
        (-99.21, 3.3, 1.7552),
        (-40.125, 2.3, None),
        (-23.108, 1.8, 1.79668),  # 10
        (-180.652, 0.1, None),
        (58.321, 7.5, 1.72825),
        (-23.773, 1.8, 1.84042),
        (546.477, d14, None),
        (107.76, 5.0, 1.5168),  # 15
        (-71.767, 0.2, None),
        (37.536, 11.5, 1.51823),
        (-28.551, 2.0, 1.86074),
        (-109.923, d19, None),
        (69.668, 6.3, 1.79631),  # 20
        (-53.656, 0.1, None),
        (57.527, 3.5, 1.51823),
        (-216.487, 2.8, None),
        (-40.485, 2.0, 1.90265),
        (80.698, d25, None),  # 25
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
