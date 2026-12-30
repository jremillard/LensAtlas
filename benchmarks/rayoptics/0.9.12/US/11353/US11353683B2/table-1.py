"""Miniature camera lens, 4 elements, 2.566 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.1163, -0.19393, 5.0525, -76.275, 660.93, -3531.5, 11789.0, -23951.0, 27083.0, -13066.0),
    2: (162.49, -0.56039, 0.80877, -2.0223, 5.8558, -14.857, 35.393, -65.178, 70.463, -31.904),
    3: (-4.6312, -0.52424, 1.4912, -9.3536, 44.637, -134.49, 258.39, -306.8, 205.22, -59.234),
    4: (1.3343, -0.21948, 0.95325, -3.3253, 7.6247, -11.699, 11.969, -7.8424, 2.9754, -0.49685),
    5: (69.728, -0.48933, 2.5127, -8.1354, 18.279, -28.25, 29.096, -18.896, 6.982, -1.1191),
    6: (-1.3769, 0.70154, -2.8719, 8.8812, -19.832, 29.906, -29.284, 17.683, -5.9141, 0.83048),
    7: (-5.3466, -0.043526, -0.20744, 0.22527, -0.1133, 0.032107, -0.0046926, 0.00015878, 4.0334e-05, -3.7204e-06),
    8: (-2.9767, -0.10189, -0.050699, 0.11566, -0.094764, 0.04607, -0.014159, 0.0026722, -0.00028006, 1.2386e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.799, 0.708, 1.5444),  # 1
    (-13.967, 0.088, None),
    (5.016, 0.93, 1.661),
    (2.521, 0.298, None),
    (-10.285, 0.628, 1.5444),  # 5
    (-0.683, 0.03, None),
    (1.281, 0.261, 1.5444),
    (0.511, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.413, None),  # 10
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
