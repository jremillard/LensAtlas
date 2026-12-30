"""Endoscope objective, 6 elements, 1 mm, f/7.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.17648, -0.026174, 0.0),
    11: (-2.2863, 0.0037904, -0.0015203, -0.00031287),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3079, 1.7682),  # 1
    (1.289, 0.4803, None),
    (2.882, 0.2463, 1.78472),
    (0.8189, 0.3853, None),
    (0.0, 1.868, 1.7725),  # 5
    (0.0, 4.1624, 1.7725),
    (-3.2267, 1.6246, None),
    (4.9893, 1.8261, 1.51633),
    (-3.9785, 1.1977, 1.84666),
    (22.2049, 1.5955, 1.56384),  # 10
    (-4.3091, 5.18319, None),  # 11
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
