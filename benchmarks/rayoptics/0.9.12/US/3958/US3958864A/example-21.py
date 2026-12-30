"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    14: (-1.0, -0.3343118, 0.04551811),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.89012, 0.085099, 1.713),  # 1
    (1.09793, 0.354786, None),
    (15.69091, 0.425843, 1.69895),
    (-3.02092, 0.002124, None),
    (1.19673, 0.160708, 1.78831),  # 5
    (0.60664, 0.299594, None),
    (1.07641, 0.324029, 1.744),
    (-0.74046, 0.346817, 1.60342),
    (2.68377, 0.068552, None),
    (-2.24088, 0.094884, 1.717),  # 10
    (-1.03112, 0.25191, None),
    (-0.59687, 0.036333, 1.80518),
    (-12.68244, 0.032165, None),
    (-2.68675, 0.119173, 1.63854),
    (-0.73659, 0.002336, None),  # 15
    (-4.98373, 0.165864, 1.78831),
    (-0.85877, 1.3907, None),  # 17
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
out["bf"] = focus(lens)
print(json.dumps(out))
