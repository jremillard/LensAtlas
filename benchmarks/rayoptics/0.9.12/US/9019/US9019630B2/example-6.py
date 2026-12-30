"""Miniature camera lens, 3 elements, 2.82 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5966, 0.0852, -0.17422, -1.5943, 3.8075, -8.3689, 0.0),
    2: (50.0, -0.2685, -0.55916, 0.8925, -5.6444, 9.2691, 0.0),
    4: (-0.92304, -0.27793, 0.9285, 8.0479, -28.352, 31.915, 0.0),
    5: (-2.431, -0.23809, 1.1429, 2.301, -4.6121, 2.7556, 0.0),
    6: (-1.3464, -0.36264, 0.15546, -0.022942, -4.967e-06, -0.024323, 0.01359),
    7: (-5.9975, -0.14843, 0.02063, -0.0046808, 0.011411, -0.00918, 0.0020862),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.214, 0.379, 1.566),  # 1
    (136.537, -0.002, None),
    (0.0, 0.402, None),
    (-0.828, 0.24, 1.633),
    (-1.13, 0.664, None),  # 5
    (1.712, 0.54, 1.65),
    (1.342, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.421, None),  # 9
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
