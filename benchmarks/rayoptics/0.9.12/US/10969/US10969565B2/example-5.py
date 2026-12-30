"""Dot projector lens, 4 lenses, 4.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7436, 0.3668, -0.36954, -0.18866, 5.9421, -8.9292, 0.0, 0.0),
    2: (0.0, 0.16699, 1.8126, -25.869, 182.03, -647.77, 1074.4, -671.69),
    3: (0.0, 1.1579, -15.512, 301.18, -9611.6, 143430.0, -1055300.0, 3038200.0),
    4: (-116.051, 7.4835, -100.85, 1714.1, -22154.0, 178050.0, -789650.0, 1471700.0),
    5: (-60.0, -1.191, 12.392, -62.949, 209.99, -437.31, 528.03, -291.09),
    6: (2.874, -2.0113, 14.239, -45.196, 59.416, 23.048, -117.93, 76.403),
    7: (9.3918, -2.1286, 14.956, -59.598, 133.75, -163.67, 89.599, 1.338),
    8: (0.2093, -0.07584, 0.49683, -0.17375, -6.0831, 23.009, -33.952, 18.892),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8305, 0.553, 1.6337),  # 1
    (3.9866, 0.6475, None),
    (-0.6444, 0.22, 1.6337),
    (1.4113, 0.4494, None),
    (-1.7664, 0.3882, 1.616),  # 5
    (-1.4512, 0.0604, None),
    (-2.3269, 0.5215, 1.6337),
    (-0.9555, -0.4256, None),
    (0.0, 0.0, None),  # 9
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
