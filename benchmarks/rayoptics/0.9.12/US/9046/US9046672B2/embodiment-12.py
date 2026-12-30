"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0848, -0.0195, 0.0169, -0.00381),
    3: (0.0, -0.0449, 0.00946, -0.00123, 0.00668),
    4: (0.0, 0.047, 0.00621, -0.0189, -0.000256),
    5: (0.0, -0.0331, -0.0119, 0.00637, -0.00506),
    6: (0.0, -0.108, 0.0122, 0.013, 0.00236),
    7: (0.0, -0.0582, 0.0222, -0.000586, 0.00122),
    8: (0.0, -0.000163, -0.0184, 0.0108, -0.00806),
    9: (0.0, -0.169, 0.0633, -0.0142, -0.00177),
    10: (0.0, -0.163, 0.0526, -0.0218, 0.00219),
    11: (0.0, 0.127, -0.0747, 0.0219, -0.00226),
    12: (0.0, 0.0882, -0.1, 0.047, -0.00701),
    13: (0.0, -0.101, 0.0184, -0.00216, 4.82e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (5.427, 0.347, 1.549),
    (-68.568, 0.05, None),
    (5.313, 0.657, 1.544),
    (-2.91, 0.114, None),  # 5
    (-29.572, 0.475, 1.622),
    (2.811, 0.504, None),
    (-4.759, 0.547, 1.562),
    (-6.888, 0.135, None),
    (4.476, 0.802, 1.544),  # 10
    (-1.734, 0.369, None),
    (-1.678, 0.3, 1.516),
    (2.752, 0.3, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.6, None),  # 15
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
