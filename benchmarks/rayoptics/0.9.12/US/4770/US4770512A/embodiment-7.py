"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 9.0512e-07, 3.1877e-10, -1.399e-13, 4.9195e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (141.0631, 8.888, 1.60311),  # 1
    (75.318, 45.6606, None),
    (-1379.1765, 14.362, 1.54771),
    (-219.4714, 3.5468, None),
    (598.1856, 5.2636, 1.58904),  # 5
    (126.0424, 37.4837, None),
    (96.511, 11.1975, 1.816),
    (144.357, 7.5869, None),
    (130.519, 20.3422, 1.816),
    (-206.9942, 0.8684, None),  # 10
    (-502.77, 5.0635, 1.63854),
    (116.9654, 11.6916, None),
    (0.0, 17.5876, None),
    (-72.6506, 9.4994, 1.51742),
    (-90.6333, 10.2639, None),  # 15
    (-69.3864, 5.9412, 1.84666),
    (314.2332, 25.2397, 1.7725),
    (-82.6406, 0.345, None),
    (2969.0568, 16.9676, 1.816),
    (-120.853, 130.690745, None),  # 20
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
