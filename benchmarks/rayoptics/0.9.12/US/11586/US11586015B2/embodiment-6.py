"""Miniature camera lens, 5 elements, 2.95 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.22974829, 0.466726238, -2.75688219, 12.4226585, -34.6800554, 60.7942714, -65.1193675, 38.8880427, -9.90480545),
    3: (0.0, -0.18139175, -0.11667028, 1.03878956, -1.70861773, -0.4739675, 6.85988474, -11.8278114, 8.96437302, -2.61800914),
    4: (0.11626519, 0.054434461, -0.29321811, 0.862015374, -1.26330714, -0.10700632, 3.19189141, -4.80193208, 3.07941123, -0.75079282),
    5: (2.56163299, 0.169255023, -1.28256764, 4.53099266, -10.1489419, 14.3712488, -12.4763027, 6.10417548, -1.36483023, 0.054466804),
    6: (0.0, -0.19173143, -0.8418023, 3.08510992, -6.13033755, 7.8927092, -5.99305266, 1.98393826, 0.235357071, -0.24288234),
    7: (-3.03384606, -0.17075241, 0.273159428, -2.19600717, 9.93413384, -24.9101748, 37.7608005, -34.4788188, 17.4247884, -3.73856342),
    8: (-50.0, -0.06759512, 0.025544607, 0.00572774, 0.002418923, 0.029497672, -0.03234349, 0.0, 0.0, 0.0),
    9: (-3.73018328, -0.07563501, 0.009664838, 0.024290162, 0.015260558, -0.0095845, 0.004368229, 0.0, 0.0, 0.0),
    11: (-7.13099461, -0.07586951, 0.108262381, 0.050118029, -0.22086977, 0.244756876, -0.12621633, 0.026849808, 5.32e-05, -0.0005641),
    12: (0.0, -0.53892445, 0.467589035, -0.33715995, 0.180485171, -0.05624789, 0.009359559, -0.0015246, 0.000233214, -2.88e-05),
    13: (-4.44150048, -0.2032617, 0.146212488, -0.06709578, 0.012229226, 0.004117438, -0.00304059, 0.00077082, -9.31e-05, 4.46e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.08, None),  # 1
    (0.0, 0.25, 1.63972),
    (0.0, 0.03, None),
    (2.73, 0.661, 1.5448),
    (-2.878, 0.03, None),  # 5
    (1.879, 0.23, 1.66121),
    (1.28, 0.562, None),
    (-5.222, 0.22, 1.66121),
    (-10.211, 0.044, None),
    (63.217, 0.589, 1.5448),  # 10
    (-1.459, 0.342, None),
    (2.853, 0.35, 1.5448),
    (0.858, 0.261, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.47, None),  # 15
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
