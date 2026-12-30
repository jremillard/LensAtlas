"""Projection lens for a television tube, 88.854 mm, six lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.979603, -7.759e-08, -3.76e-10, 4.158e-14, 5.735e-18),
    2: (3.443852, -5.298e-08, -4.468e-10, 1.225e-13, -9.121e-18),
    4: (-2.028168, -4.095e-08, -1.209e-11, -6.173e-14, -2.029e-17),
    5: (-1.592399, 1.854e-08, -1.559e-10, -2.062e-14, -1.821e-17),
    9: (-1650.645354, -1.206e-07, 6.508e-10, 1.161e-13, -1.683e-16),
    10: (6.43883, 1.338e-06, 2.611e-10, 5.949e-13, -2.854e-16),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (83.31297, 8.0, 1.4915),  # 1
    (113.05977, 26.860717, None),
    (0.0, 0.0, None),
    (-97.69183, 8.0, 1.4915),
    (-97.51246, 0.191678, None),  # 5
    (74.19931, 24.035511, 1.6),
    (-103.81774, 3.5, 1.6938),
    (-219.5759, 15.829046, None),
    (-788.22253, 8.0, 1.4915),
    (-156.39496, 34.087534, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (0.0, 14.1, 1.5399),
    (-350.0, 0.0, None),  # 14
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
