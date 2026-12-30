"""Wide-angle lens, 5 elements, 1.64 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    1: (99.0, 0.31143, 1.15, -14.988, 101.71, -449.23, 1352.1, -2814.1, 4044.3, -3935.1, 2472.0, -903.58, 145.76),
    2: (-0.3472, 0.68468, 3.7422, -45.847, 33.316, 5372.0, -71223.0, 489700.0, -2086800.0, 5692500.0, -9682500.0, 9345400.0, -3902100.0),
    4: (85.9187, -0.84687, 97.534, -8325.4, 421310.0, -13747000.0, 301320000.0, -4525700000.0, 46675000000.0, -324830000000.0, 1457100000000.0, -3802400000000.0, 4383800000000.0),
    5: (0.905, 1.0554, -57.678, 1547.5, -26245.0, 294150.0, -2250500.0, 11928000.0, -43732000.0, 108610000.0, -173910000.0, 161390000.0, -65625000.0),
    6: (41.0376, 0.058273, -8.5055, 141.82, -1233.7, 3979.8, 23548.0, -322260.0, 1663800.0, -4908600.0, 8656500.0, -8521400.0, 3613700.0),
    7: (6.2253, -0.0036525, -2.9674, 36.958, -284.48, 1430.0, -4848.9, 11328.0, -18276.0, 19928.0, -13900.0, 5520.4, -927.41),
    8: (-5.3964, 0.47886, -2.3929, -3.2892, 128.88, -930.47, 3756.2, -9740.4, 16943.0, -19782.0, 14917.0, -6570.3, 1283.0),
    9: (-1.9387, 0.54016, -3.794, 7.6158, 28.963, -256.74, 903.3, -1923.3, 2667.8, -2420.5, 1384.3, -452.85, 64.622),
    10: (-1.1253, 0.098695, -3.814, 16.196, -44.299, 85.321, -116.9, 113.39, -76.825, 35.415, -10.56, 1.8339, -0.14071),
    11: (-0.8875, -1.0551, 1.3957, -1.9629, 2.4206, -2.3341, 1.655, -0.84295, 0.30391, -0.075706, 0.012403, -0.0012026, 5.2276e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.9054, 0.4033, 1.55),  # 1
    (2.413, 0.3544, None),
    (0.0, 0.0111, None),
    (4.717, 0.6338, 1.55),
    (-1.0845, 0.0688, None),  # 5
    (-5.0374, 0.23, 1.68),
    (4.5094, 0.1413, None),
    (-5.6953, 0.7062, 1.55),
    (-0.8259, 0.03, None),
    (1.4495, 0.5295, 1.67),  # 10
    (0.7024, 0.6414, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1591, None),  # 13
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
