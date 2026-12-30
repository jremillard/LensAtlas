"""Zoom lens, 18 elements, 28.8 to 195 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d32, d34
    1: (0.6, 19.65, 4.8, 1.5, 40.38894),
    2: (23.788, 9.411, 1.3, 5.0, 54.625684),
    3: (38.538, 0.8, 0.8, 5.5, 64.241389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -4.2582e-05, -4.9696e-08, -7.7675e-10, 4.4972e-12, -3.2668e-15),
}  # fmt: skip


def rows(d5, d14, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (142.009, 2.0, 1.84666),  # 1
        (63.0, 9.0, 1.67),
        (-421.628, 0.15, None),
        (42.081, 5.8, 1.618),
        (92.583, d5, None),  # 5
        (83.645, 1.2, 1.85),
        (15.0, 5.2, None),
        (-243.241, 2.5, 1.7985),
        (-36.067, 1.1, 1.7725),
        (27.207, 0.2, None),  # 10
        (21.566, 3.0, 1.75),
        (7429.417, 1.3, None),
        (-24.041, 1.1, 1.7545),
        (-85.519, d14, None),
        (0.0, 1.0, None),  # 15
        (24.641, 3.0, 1.51728),
        (-105.581, 0.12, None),
        (39.937, 2.0, 1.5168),
        (239.384, 0.12, None),
        (40.841, 2.5, 1.51823),  # 20
        (197.755, 1.2, None),
        (-36.971, 1.2, 1.84666),
        (-296.208, d23, None),
        (62.284, 2.0, 1.59551),
        (-214.492, 0.2, None),  # 25
        (74.062, 2.0, 1.5168),
        (-50.848, 3.0, None),
        (-305.73, 0.035, 1.5179),
        (-305.73, 1.2, 1.834),
        (21.472, 1.0, None),  # 30
        (27.892, 3.0, 1.54072),
        (-44.997, d32, None),
        (-26.77, 1.5, 1.58913),
        (-63.747, d34, None),  # 34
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
