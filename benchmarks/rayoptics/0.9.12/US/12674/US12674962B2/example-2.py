"""Miniature camera lens, 4 elements, 1.84 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-5.5482, 0.64942, 12.061, -420.51, 7453.0, -80733.0, 544800.0, -2236800.0, 5115500.0, -5003300.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-56.81, 0.2086, -6.3867, 135.26, -2569.9, 29367.0, -206050.0, 864570.0, -1990400.0, 1932700.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-99.0, -1.0465, 1.8482, -112.22, 1530.8, -12780.0, 65102.0, -206500.0, 413490.0, -411810.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.25834, 2.018, -96.801, 1292.0, -9707.9, 43891.0, -119360.0, 181990.0, -119390.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-10.497, 0.29167, -1.9383, -17.739, 450.89, -3115.1, 10735.0, -20355.0, 20428.0, -8544.7, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.0906, -0.045217, -0.6713, 32.7, -315.56, 1575.7, -4238.6, 6276.5, -4855.3, 1540.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, -2.9426, 8.8408, -19.788, 11.041, 120.35, -528.51, 1196.3, -1754.1, 1765.8, -1235.7, 592.21, -185.64, 34.311, -2.836),
    9: (-1.0, -4.2402, 16.823, -60.776, 176.79, -396.81, 676.67, -870.35, 838.69, -599.15, 311.65, -114.42, 28.048, -4.1142, 0.27285),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.107, None),  # 1
    (0.907, 0.289, 1.54),
    (2.589, 0.233, None),
    (32.446, 0.19, 1.67),
    (6.857, 0.123, None),  # 5
    (-1.109, 0.39, 1.54),
    (-0.597, 0.078, None),
    (0.798, 0.255, 1.54),
    (0.464, 0.423, None),
    (0.0, 0.145, 1.52),  # 10
    (0.0, 0.343, None),  # 11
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
