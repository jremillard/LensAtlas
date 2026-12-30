"""Camera lens, 5 elements, 5.08 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.001267, -5.2617e-05, 9.7357e-07),
    2: (0.0, 0.00030439, -5.5298e-06, -1.6566e-05),
    9: (0.0, -0.0010163, 1.5447e-05, -1.4079e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-39.997, 1.732, 1.5251),  # 1
    (3.628, 3.104, None),
    (7.864, 2.111, 1.85),
    (-19.144, 2.661, None),
    (0.0, 1.199, None),  # 5
    (-6.265, 0.75, 1.7985),
    (10.028, 3.138, 1.7725),
    (-6.424, 0.317, None),
    (6.4, 1.981, 1.5251),
    (1633.346, 1.607, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 1.998608, None),  # 12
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
