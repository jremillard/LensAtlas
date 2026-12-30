"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.0442e-06, -1.6473e-10, 4.7666e-15, -5.1029e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (211.364, 10.6196, 1.58875),  # 1
    (88.6519, 52.5418, None),
    (513.1778, 18.8774, 1.58875),
    (-486.5498, 0.3622, None),
    (271.7749, 18.3096, 1.80518),  # 5
    (-2061.1302, 11.1279, 1.59551),
    (82.7968, 34.4311, None),
    (99.3778, 28.5352, 1.72),
    (-173.1764, 0.5916, None),
    (-2067.0856, 4.9348, 1.59551),  # 10
    (141.7259, 11.8978, None),
    (0.0, 15.3023, None),
    (-145.5991, 8.0338, 1.504),
    (0.0, 14.187, None),
    (-89.9779, 5.2039, 1.84666),  # 15
    (270.7431, 27.2056, 1.816),
    (-81.6984, 0.3544, None),
    (2024.6124, 15.5461, 1.816),
    (-152.0902, 130.725121, None),  # 19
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
