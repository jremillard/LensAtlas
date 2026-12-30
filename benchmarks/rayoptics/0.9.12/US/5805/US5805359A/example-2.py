"""Camera lens, 8 elements, 28.25 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.5387e-06, 1.5947e-08, 1.397e-11, -2.0336e-13),
    14: (0.0818, -4.1008e-05, 6.1779e-07, -5.7324e-09, 2.24e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.8061, 1.85, 1.48749),  # 1
    (16.8902, 3.578, None),
    (24.6507, 5.296, 1.84666),
    (25.6113, 5.443, None),
    (20.1463, 5.645, 1.80518),  # 5
    (9.7186, 5.253, 1.56965),
    (-48.8544, 0.515, None),
    (0.0, 1.714, None),
    (-19.9631, 2.2, 1.60323),
    (18.6011, 4.544, 1.7725),  # 10
    (-24.3183, 4.349, None),
    (261.7147, 2.898, 1.6968),
    (-34.6477, 11.664, None),
    (-13.5483, 0.9, 1.48749),
    (-70.3472, 9.783881, None),  # 15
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
