"""Camera lens, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-13.3, 0.319, 0.0697, -0.11, -1.23, -0.573, 5.59, -4.36),
    4: (-24.2, -0.0284, 0.105, -0.00218, -0.296, -0.0945, 0.238, 0.1),
    5: (-15.1, 0.107, -0.392, 0.446, 0.0717, -0.854, 0.501, 0.274),
    8: (-10.94, 0.224, -0.443, 0.232, 0.28, -0.217, -0.488, 0.494),
    9: (-54.1, 0.0194, 0.0636, -0.0854, -0.0953, 0.0945, 0.195, -0.217),
    12: (1.0, -0.0768, 0.068, -0.0186, 0.0218, 0.0436, 0.0237, -0.0357),
    13: (5.86, -0.409, 0.0361, 0.0659, 0.0684, -0.0188, -0.00609, -0.00145),
    16: (-1.821, -0.448, 0.364, -0.0746, -0.0387, 0.00935, 0.00795, -0.0026),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64, 0.2, 1.48),  # 1
    (0.0, 0.25, 1.5231),
    (0.0, 0.15, 1.48),
    (-2.06, 0.08, None),
    (-17.2, 0.03, 1.58),  # 5
    (0.0, 0.25, 1.5231),
    (0.0, 0.03, 1.58),
    (1.37, 0.31, None),
    (3.7, 0.09, 1.48),
    (0.0, 0.79, 1.5231),  # 10
    (0.0, 0.14, 1.48),
    (-3.57, 0.59, None),
    (4.92, 0.03, 1.48),
    (0.0, 0.25, 1.5231),
    (0.0, 0.39, 1.48),  # 15
    (1.23, 0.4, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.12, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
out["f_g1"] = focal_length(build(ROWS[0:4], first=1))
out["f_g2"] = focal_length(build(ROWS[4:8], first=5))
out["f_g3"] = focal_length(build(ROWS[8:12], first=9))
out["f_g4"] = focal_length(build(ROWS[12:16], first=13))
print(json.dumps(out))
