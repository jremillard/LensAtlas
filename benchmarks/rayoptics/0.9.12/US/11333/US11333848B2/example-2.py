"""Miniature camera lens, 4 elements, 3.64 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1435, 0.047963, 0.046242, -0.13897, 0.22187, -0.18342, 0.00017905),
    3: (-90.0, 0.017252, -0.20286, -0.68969, 1.6033, -0.96693, -0.0017109),
    4: (44.488, 0.23056, -0.31943, -0.34116, 1.1953, -0.64491, -0.0010429),
    5: (90.0, 0.24756, -0.10973, -0.078773, 0.90647, -1.5234, 1.1169),
    6: (-17.368, -0.14586, -0.21413, 1.1575, -3.0438, 3.7398, -1.9076),
    7: (-4.5588, -0.16518, 0.15273, -0.11745, 0.06441, -0.016762, 0.0013438),
    8: (-26.339, -0.13901, 0.060831, -0.0053724, -0.001645, 0.0004046, -2.6221e-05),
    9: (-12.803, -0.073089, 0.02425, -0.0050588, 0.00041274, 2.1219e-05, -3.6358e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.239, None),  # 1
    (1.348, 0.786, 1.54),
    (68.37, 0.055, None),
    (-6.094, 0.221, 1.66),
    (25.381, 0.427, None),  # 5
    (-2.634, 1.169, 1.54),
    (-1.042, 0.363, None),
    (-2.945, 0.3, 1.54),
    (1.648, 0.168, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.62, None),  # 11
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
