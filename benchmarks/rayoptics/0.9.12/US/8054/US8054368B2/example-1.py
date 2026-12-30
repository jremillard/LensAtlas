"""Miniature camera lens, 4 elements, 5.277 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.2112974, -0.02464958, 0.05275897, -0.12023671, 0.05100521, 0.04176113, -0.01010916, -0.0461262, 0.01953189),
    2: (-11.003433, -0.0047597, -0.02553074, -0.01379899, -0.01198224, 0.00539686, 0.01124139, -0.01613398, 0.00437339),
    3: (0.5512739, -0.0011881, -0.1326322, 0.10838046, 0.00206148, -0.04216384, 0.00198517, 0.04783041, -0.0200911),
    4: (-10.27864, -0.1012282, -0.11447178, 0.1266596, 0.00449924, -0.02944682, -0.00473446, 0.00920799, 0.00141127),
    5: (-51.089633, -0.13043949, 0.06749931, 0.003393, -0.01076773, -0.0096604, -0.0001987, 0.00284438, -0.00122221),
    6: (9.0261225, -0.01717648, -0.00600583, -0.0052132, -0.00090616, -0.00162871, -0.00057243, 0.00043875, -4.603e-05),
    7: (-11.069779, 0.03412823, -0.07001306, -0.00663654, 0.00200906, 0.00239877, -0.00064428, -7.006e-05, 7.089e-05),
    8: (-5.2265316, 0.03095479, -0.07589071, 0.02710552, -0.00354984, -0.00120134, 0.00045058, 8.157e-05, -3.85e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.07, 1.11, 1.47136),  # 1
    (-15.959, 0.8, None),
    (-2.162, 0.679, 1.60595),
    (-9.117, 0.1, None),
    (6.048, 1.0, 1.51007),  # 5
    (29.492, 0.314, None),
    (2.16, 1.1, 1.51007),
    (1.782, 0.7, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.376, None),  # 10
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
