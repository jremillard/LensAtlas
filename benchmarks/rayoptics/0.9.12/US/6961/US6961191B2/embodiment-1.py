"""Miniature camera lens, 3 elements, 6.13 mm, f/4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-3.3107, 0.0, -0.041808, 0.0, 0.013571, 0.0, -0.0018601, 0.0, 0.00014069),
    4: (-3.2145, 0.0, -0.067017, 0.0, 0.030785, 0.0, -0.0067234, 0.0, 0.00056865),
    5: (-3.3181, -0.0012792, -0.037406, 0.02996, -0.012381, 0.0066544, -0.0034, 0.00095797, -0.00010389),
    6: (-1.9217, 0.023564, -0.054381, 0.0078752, 0.0082521, -0.0023741, -0.0009, 0.00051435, -7.0501e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.6684, 2.0, 1.48749),  # 1
    (46.1708, 1.76, None),
    (-1.3669, 1.0, 1.50869),
    (-1.7581, 0.1, None),
    (2.4462, 1.65, 1.50869),  # 5
    (3.0652, 1.84, None),
    (0.0, 1.0, 1.5168),
    (0.0, -0.001066, None),  # 8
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
