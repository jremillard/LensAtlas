"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 8.8692e-07, 2.2057e-10, -1.0552e-13, 3.1757e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (164.1239, 8.9717, 1.60311),  # 1
    (73.3433, 41.1573, None),
    (932.0756, 13.805, 1.58267),
    (-295.9703, 6.9013, None),
    (213.313, 12.8309, 1.80518),  # 5
    (237.4965, 3.6139, 1.49831),
    (86.9413, 29.8399, None),
    (95.4424, 34.509, 1.6425),
    (-142.9065, 1.7284, None),
    (0.0, 5.4955, None),  # 10
    (413.2088, 2.9224, 1.58904),
    (88.1594, 23.2212, None),
    (-53.4586, 6.6922, 1.504),
    (-98.7747, 5.5373, None),
    (-82.0987, 4.0442, 1.84666),  # 15
    (340.9848, 25.2433, 1.7725),
    (-78.4058, 0.3451, None),
    (1532.1063, 18.9786, 1.7725),
    (-111.1287, 130.761019, None),  # 19
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
