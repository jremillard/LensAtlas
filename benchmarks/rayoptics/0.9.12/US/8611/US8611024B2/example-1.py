"""Wide-angle lens, 4 elements, 0.808 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.343295, -0.0978649, 0.00870702, -0.00056043, -0.00299867, 0.00143484, 0.000111984, -4.57905e-05, -1.22159e-05, -2.94983e-06, -1.40611e-06, 8.90612e-07, -4.1641e-08, 3.31963e-08, 3.00186e-09, -4.33895e-09, -6.35606e-10, 2.36427e-10),
    4: (-1.0, 0.728296, -0.532331, 0.377955, 0.284719, -0.192696, -0.236531, -0.0296579, 0.0820296, 0.0575094, -0.0145946, 0.0112291, -0.00970787, -0.00492171, -0.0024022, 0.00109998, 0.000907064, 0.000617705, -0.000370408),
    5: (-1.0, 0.304161, -0.273038, 0.270846, 0.039901, -0.358624, 0.305399, -0.0997328, 0.0318463, -0.0279721, 0.00444773, -0.00490633, 0.00467031, 0.00326695, 0.00148792, -0.00227945, 0.000107266, -0.000593021, 0.000358924),
    6: (-1.0, 0.0273701, 0.156332, -0.338766, 0.0859187, 0.541637, -0.428278, -0.0897063, -0.188562, 0.180257, 0.587518, -0.367626, -0.16845, 0.0207888, -0.0575812, -0.192509, 0.367908, 0.0278838, -0.108045),
    8: (-1.0, 0.0889421, -1.2304, 2.6843, 16.8284, -115.965, 259.907, -260.492, 358.071, 103.36, -5369.53, 12160.1, -4837.41, -444.322, -26728.0, 27423.3, 41766.2, -74594.5, 30337.1),
    9: (-1.0, 0.0990101, -0.875626, 2.82533, -4.02792, 1.60063, 0.917438, 1.26086, -1.23462, -4.7985, 6.01088, -1.28388, -0.0521086, -0.706317, -0.0340115, 0.352817, -0.0507256, 0.00906835, -0.0182203),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.677, 1.2, 1.7762),  # 1
    (4.0484, 2.5072, None),
    (-1.2226, 1.1, 1.53341),
    (-16.2573, 0.4439, None),
    (2.9517, 2.11, 1.61965),  # 5
    (-8.6594, 0.4301, None),
    (0.0, 0.2583, None),
    (11.4724, 1.5978, 1.53341),
    (-1.0494, 1.847042, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
