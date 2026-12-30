"""Miniature camera lens, 6 elements, 2.63 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-18.17491, 0.21693, -0.2044728, 0.1578102, -0.0820143, 0.02707716, -0.005246273, 0.0004467945),
    2: (0.0, 0.2760606, -0.3769306, 0.4046169, -0.2858376, 0.1203639, -0.02769246, 0.002696449),
    3: (0.0, -0.1633671, -0.1334469, -0.4875305, 1.819717, -2.801462, 2.182264, -0.6862093),
    4: (0.0, -0.2789724, 0.3433659, -0.3499424, -6.487926, 38.30395, -80.69989, 65.65273),
    6: (0.0, -0.02311904, -0.2467144, 1.993419, -11.16826, 31.0139, -40.97793, 19.83074),
    7: (-0.1882321, -0.1868436, 0.05277028, -0.5722112, 2.128245, -4.465361, 4.277189, -1.28073),
    8: (0.0, -0.9528093, 3.092423, -10.96615, 31.51884, -49.61779, 39.38667, -12.43537),
    9: (-20.89905, -0.4878227, 1.188854, -6.126587, 14.54528, -15.96661, 8.402463, -1.728885),
    10: (0.0, 1.495585, -3.519234, 4.21543, -2.976992, 1.549548, -0.6243346, 0.1292875),
    11: (0.0, -0.1525222, 1.642551, -3.630374, 3.813803, -2.079363, 0.570678, -0.06220736),
    12: (-15.88819, -0.05922317, -0.2202408, 0.2909752, -0.1668678, 0.05170383, -0.00845955, 0.0005686897),
    13: (-0.9109162, -0.2863073, 0.1446508, -0.05508812, 0.01418476, -0.002335886, 0.0002196924, -8.980117e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.1321, 0.383, 1.639),  # 1
    (-6.5775, 0.1287, None),
    (1.1425, 0.2991, 1.661),
    (1.0223, 0.3754, None),
    (0.0, 0.0672, None),  # 5
    (3.1398, 0.5902, 1.544),
    (-1.5854, 0.451, None),
    (-1.1845, 0.3, 1.661),
    (-2.4107, 0.0504, None),
    (-1.345, 0.4066, 1.535),  # 10
    (-1.5251, 0.02, None),
    (1.2408, 0.8962, 1.614),
    (1.3629, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.4286, None),  # 15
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
out["ih"] = None  # this program cannot calculate it
print(json.dumps(out))
