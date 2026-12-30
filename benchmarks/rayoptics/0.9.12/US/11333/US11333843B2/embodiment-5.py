"""Miniature camera lens, 4 elements, 1.05 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-14.586, 2.1283, -33.566, 364.95, -9178.4, 70879.0, -366780.0, 935840.0),
    3: (4.1748, -4.6581, 35.925, -1041.1, 13833.0, -85167.0, 217350.0, 3652.8),
    4: (-0.62391, -4.0508, 142.45, -1663.0, 16096.0, -76586.0, 197980.0, -314930.0),
    5: (-0.079467, -4.5178, 116.17, -1286.3, 8831.6, -32896.0, 57773.0, 3293.3),
    6: (101.93, 2.4936, -16.534, 139.19, -4680.0, 52398.0, -269230.0, 541620.0),
    7: (-8.738, 5.3854, -80.347, 836.6, -5045.6, 14236.0, -4206.4, -39243.0),
    8: (-14.669, -0.15761, -75.482, 866.9, -4786.7, 13250.0, -12816.0, -8154.1),
    9: (-4.8111, -3.9882, 16.202, -41.44, 32.57, 71.844, -136.9, -24.38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.012, None),  # 1
    (0.784, 0.293, 1.54),
    (-0.914, 0.099, None),
    (-0.302, 0.161, 1.64),
    (-0.559, 0.02, None),  # 5
    (-6.837, 0.178, 1.54),
    (-0.528, 0.021, None),
    (0.685, 0.157, 1.54),
    (0.351, 0.351, None),
    (0.0, 0.145, 1.52),  # 10
    (0.0, 0.1, None),  # 11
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
