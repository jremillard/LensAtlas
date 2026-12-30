"""Projection lens, 6 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.1595363, 0.1183457, -0.9719508, 1.893372, -0.02629297, -3.333883, 3.531896, -1.238662, 0.02639652, 0.01532078, 0.007675636, 0.003523095),
    2: (-1.0, -0.1572701, 0.06579542, -0.08918996, -0.509767, 1.880893, 1.635896, -7.544198, 5.305707, -0.2289742, -0.1281002, -0.06528477, -0.03131123),
    12: (0.0, 0.0, -0.05778475, 0.03942599, -0.05965888, -0.006449017, -0.03035045, -0.0009497487, -0.04429695, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, -0.0299683, 0.07613995, -0.07921494, -0.01174333, -0.05130898, -0.003289552, 0.001115004, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.274, 0.15, 1.491),  # 1
    (0.614, 1.5, None),
    (0.0, 0.33, None),
    (1.936, 0.29, 1.7234),
    (-6.33, 1.23, None),  # 5
    (-1.05, 0.06, 1.8052),
    (2.981, 0.03, None),
    (4.935, 0.46, 1.5163),
    (-1.243, 0.01, None),
    (2.508, 0.58, 1.4875),  # 10
    (-1.737, 0.01, None),
    (1.975, 0.28, 1.491),
    (9.421, 0.54, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.002808742, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
