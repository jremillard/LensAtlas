"""Zoom lens, 22 elements, 28.8666 to 193.9354 mm, f/3.8225 to 6.5351. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d30, d35, d37
    1: (0.5, 21.0106, 4.0002, 7.1838, 2.9264, 14.4998, 1.17),
    2: (16.1634, 10.7698, 1.6038, 7.8794, 10.0378, 21.6826, 1.14),
    3: (47.8025, 0.5, 0.5, 2.2418, 24.9891, 34.2369, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.7668e-06, 1.48799e-09, 3.31242e-11, -2.28534e-13, 7.67355e-16),
    14: (0.0, -9.8159e-06, -6.0629e-09, 1.43512e-11, 3.27198e-13, 0.0),
    28: (0.0, -1.35413e-07, 1.84132e-08, 2.69727e-10, 1.94253e-12, 0.0),
    33: (0.0, 2.42519e-05, 2.45297e-08, 1.99861e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d27, d30, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (83.6207, 0.8, 2.001),  # 1
        (61.2382, 7.9291, 1.497),
        (5602.9537, 0.2, None),
        (59.433, 6.3184, 1.497),
        (294.4748, d5, None),  # 5
        (99.0921, 0.3, 1.5146),
        (96.4182, 1.0, 1.72916),
        (16.1683, 5.2702, None),
        (-72.259, 0.8, 1.72916),
        (17.427, 5.4028, 1.85026),  # 10
        (-93.3368, 2.5519, None),
        (-20.4968, 0.8, 1.72916),
        (-40.595, 0.2, 1.5146),
        (-40.595, d14, None),
        (0.0, 1.0, None),  # 15
        (27.3465, 0.8, 1.95375),
        (15.7773, 5.5233, 1.497),
        (-15.1844, 0.8, 1.72916),
        (-52.6882, 0.2, None),
        (25.843, 3.8046, 1.84666),  # 20
        (52.5542, d21, None),
        (67.5638, 4.5662, 1.497),
        (-20.0463, 0.8, 1.881),
        (-27.3367, 0.2015, None),
        (33.6991, 0.8663, 2.001),  # 25
        (12.2474, 5.9466, 1.62004),
        (-154.3691, d27, None),
        (438.5022, 0.2, 1.5146),
        (518.3121, 0.8, 1.497),
        (24.2254, d30, None),  # 30
        (112.0159, 4.3257, 1.54072),
        (-39.9643, 8.6233, None),
        (-17.5551, 0.2, 1.5146),
        (-20.1604, 1.0, 1.48749),
        (-211.8337, d35, None),  # 35
        (0.0, 2.5, 1.5168),
        (0.0, d37, None),  # 37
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
