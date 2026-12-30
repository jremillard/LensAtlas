"""Projection lens for a television tube, 56.427 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.695e-06, -5.293e-09, -2.771e-12, 1.523e-15, 1.983e-18, -2.673e-22),
    2: (0.0, -4.269e-06, -4.995e-09, 1.199e-12, 2.761e-15, 5.775e-19, -1.528e-21),
    3: (0.0, 3.864e-06, 9.202e-12, 9.401e-14, -8.897e-17, -1.929e-19, -5.911e-22),
    4: (-1.0, 4.943e-06, 1.064e-09, -2.424e-12, -1.442e-15, 1.528e-18, 2.049e-22),
    9: (0.0, -2.987e-06, 9.284e-10, -1.053e-11, 1.014e-14, 2.234e-17, -2.144e-20),
    10: (0.01, 1.387e-06, -1.133e-09, 1.706e-12, 2.638e-15, 2.175e-18, 6.418e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.933, 7.7, 1.492),  # 1
    (98.14, 5.569, None),
    (-65.901, 5.5, 1.492),
    (-113.517, 0.098, None),
    (54.79, 7.0, 1.589),  # 5
    (123.758, 0.88, None),
    (95.292, 11.0, 1.589),
    (-99.491, 14.405, None),
    (-97.613, 7.7, 1.492),
    (-50.253, 18.735, None),  # 10
    (-29.649, 6.0, 1.527),
    (-38.521, 5.0, 1.412),
    (-350.0, 6.0, 1.527),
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
