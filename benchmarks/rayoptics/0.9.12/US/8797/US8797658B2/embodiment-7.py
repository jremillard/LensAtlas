"""Miniature camera lens, 3 elements, 2.06 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.131, 0.11183, 0.37176, -2.4639, 10.791, -153.86, 0.0, 0.0),
    3: (-90.0, -0.49794, -2.9598, 23.642, -227.36, 495.85, 0.0, 0.0),
    4: (-1.4852, -0.30065, -19.061, 263.07, -1668.6, 3580.2, 0.0, 0.0),
    5: (0.53895, -1.7663, 9.9039, -28.59, 75.109, -128.54, 103.41, 0.0),
    6: (-3.3224, -2.3157, 5.6956, -8.1336, 6.598, -2.2543, 0.0, 0.0),
    7: (-1.5308, -1.6323, 2.8719, -3.3637, 1.7801, 0.45016, -1.0778, 0.38643),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.086, None),  # 1
    (0.786, 0.405, 1.544),
    (-33.495, 0.231, None),
    (-0.876, 0.498, 1.64),
    (-3.393, 0.17, None),  # 5
    (0.745, 0.419, 1.544),
    (0.76, 0.35, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.248, None),  # 9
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
