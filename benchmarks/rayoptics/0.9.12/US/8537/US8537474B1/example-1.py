"""Miniature camera lens, 3 elements, 2.85 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.080031, 0.010641, -0.15747, 0.37791, -0.64855, -1.4141, 0.0),
    2: (0.0, -0.083465, 0.069562, -1.1884, -0.62387, 3.3805, 0.0),
    4: (0.72447, -0.097511, 0.12697, 1.8885, -5.7166, -2.1631, 7.2831),
    5: (-3.6823, -0.26228, 0.59457, -0.20606, 0.19165, -0.29121, 0.23209),
    6: (-7.8188, -0.31187, 0.21103, -0.0591, 0.00027403, -0.0021912, 0.0017612),
    7: (-5.1165, -0.22174, 0.1252, -0.055857, 0.011596, -0.00027258, -0.00039578),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.09, 0.427, 1.544),  # 1
    (8.361, 0.042, None),
    (0.0, 0.413, None),
    (-1.143, 0.566, 1.634),
    (-1.638, 0.431, None),  # 5
    (1.33, 0.464, 1.544),
    (1.057, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.267, None),  # 9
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
