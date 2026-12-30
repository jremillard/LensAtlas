"""Miniature camera lens, 3 elements, 0.96 mm, f/2.239. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-9.3514, 0.37897, -0.34393, -0.34029, 2.0987, -4.2682, 5.3508, -4.6073, 2.8254, -1.2464, 0.39266, -0.086142, 0.012487, -0.0010733, 4.1319e-05),
    2: (28.7371, 1.0372, -1.647, 22.682, -265.31, 1574.6, -4614.8, 1767.7, 37674.0, -153730.0, 320580.0, -408120.0, 319810.0, -142250.0, 27550.0),
    4: (35.4285, 3.0879, -1210.8, 174540.0, -14203000.0, 733340000.0, -25635000000.0, 629400000000.0, -11062000000000.0, 139860000000000.0, -1261400000000000.0, 7912500000000000.0, -3.2767e+16, 8.0445e+16, -8.8562e+16),
    5: (-0.4624, 0.63671, 20.8, -617.18, 9143.1, -75087.0, 267730.0, 966180.0, -17206000.0, 101590000.0, -353310000.0, 783760000.0, -1094300000.0, 880030000.0, -311600000.0),
    6: (-54.2403, 1.4734, -19.156, -128.25, 5793.9, -78913.0, 643830.0, -3557900.0, 13913000.0, -39046000.0, 78270000.0, -109450000.0, 101450000.0, -56003000.0, 13936000.0),
    7: (-2.9906, -0.56084, -10.7, 153.8, -1192.3, 6201.5, -23001.0, 62492.0, -125680.0, 186740.0, -202140.0, 154720.0, -79228.0, 24316.0, -3377.4),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.1899, 0.5272, 1.55),  # 1
    (-5.1775, 0.8942, None),
    (0.0, 0.0091, None),
    (2.9022, 1.0572, 1.55),
    (-0.5157, 0.1, None),  # 5
    (1.4542, 0.2334, 1.68),
    (0.6422, 0.4815, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3434, None),  # 9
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
