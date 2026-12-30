"""Wide-angle lens, 7 elements, 2.314 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.000287279, 3.97431e-08, 1.00975e-12, 1.89295e-17, 2.8291e-22),
    4: (0.0, 0.000287279, 3.97431e-08, 1.00975e-12, 1.89295e-17, 2.8291e-22),
    9: (0.0, -0.000663574, 1.26971e-09, 5.56467e-14, 4.83322e-19, 0.0),
    10: (0.0, 0.000957566, 3.78546e-09, -4.77653e-15, -1.4872e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.6292, 1.0, 1.50956),  # 1
    (2.6725, 1.3, None),
    (9.6292, 1.0, 1.50956),
    (2.6725, 1.3, None),
    (-7.6693, 2.5, 1.50596),  # 5
    (-5.6728, 0.45, None),
    (3.8962, 0.75, 1.85026),
    (2.7669, 0.1, None),
    (3.3088, 2.87, 1.50956),
    (-4.3181, 0.1, None),  # 10
    (0.0, 0.92, None),
    (8.784, 2.3, 1.804),
    (-3.3405, 0.18, None),
    (-2.9194, 1.0, 1.92286),
    (-15.4653, 0.2, None),  # 15
    (0.0, 0.3, 1.51633),
    (0.0, 1.73, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.209, None),  # 19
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
