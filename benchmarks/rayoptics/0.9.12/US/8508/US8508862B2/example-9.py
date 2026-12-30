"""Camera lens, 4 elements, 4.44 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.1576822628, -0.001520154484, 0.00266251975, -0.0009758866928, -0.0009519067904, 0.001245454952, -0.0005159403747, 9.677178223e-05, -6.158874156e-06),
    5: (-2.733952824, 9.823966293e-05, 0.0003370229172, 0.001893714011, 0.0002972914701, -0.001431260743, 0.0009742702943, -0.0002866958559, 3.596274216e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-200.0, 0.9, 1.58913),  # 1
    (3.0356, 5.027, None),
    (0.0, 0.234, None),
    (5.8064, 3.0, 1.864),
    (-7.0066, 0.578, None),  # 5
    (-12.6813, 0.761, 1.92286),
    (6.1165, 0.217, None),
    (9.388, 2.0, 1.62299),
    (-6.4585, 5.847, None),
    (0.0, 0.45, 1.5168),  # 10
    (0.0, 0.5, None),  # 11
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
