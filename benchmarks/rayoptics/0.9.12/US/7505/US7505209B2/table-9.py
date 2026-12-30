"""Projection lens, 11 elements, 7.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.9721, 9.19345e-06, -1.0524e-08, 6.64938e-12, -1.65662e-15),
    2: (-3.12148, 3.42407e-05, -3.219e-08, 6.0885e-12, 6.60979e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (73.98326099, 5.81426, 1.49),  # 1
    (23.9547, 12.7476, None),
    (46.256, 2.4504, 1.81),
    (18.7413, 14.4093, None),
    (-37.7267, 2.4203, 1.59),  # 5
    (23.7231, 10.9481, 1.62),
    (-133.1573, 57.0101, None),
    (52.1309, 7.1712, 1.67),
    (-40.8464, 2.7971, 1.85),
    (-130.1547, 43.844, None),  # 10
    (-199.1652, 8.7867, 1.49),
    (-14.2711, 1.3262, 1.81),
    (-66.7175, 3.0105, None),
    (57.085, 9.5318, 1.49),
    (-29.9222, 0.385, None),  # 15
    (35.5914, 1.6676, 1.84),
    (17.2416, 11.0361, 1.5),
    (-60.7403, 7.7594, None),
    (0.0, 18.0, 1.52),
    (0.0, 4.0, None),  # 20
    (0.0, 3.0, 1.49),
    (0.0, 0.483, None),  # 22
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
