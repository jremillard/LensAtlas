"""Wide-angle lens, 3 elements, 1.84 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1511.0, 0.0397, -0.0317, 0.00364, 0.00677, -0.00329, 0.000439, 3.17e-05, -8.53e-06, -1.57e-08, -1.34e-08, -5.33e-09, -1.45e-09, -1.58e-10, 1.12e-10, -3.9e-12, 2.54e-13, 6.47e-13, 4.23e-13),
    2: (-0.9051, -0.0342, 0.00829, -0.016, 0.00715, 0.00171, -0.00171, 0.00399, -0.00166, 0.000594, 0.000128, -1.98e-05, -7.8e-05, -7.71e-05, -5.92e-05, -1.63e-05, -5.15e-06, 2.19e-06, 6.5e-06),
    3: (-0.9745, 0.0154, -0.00732, -0.0225, -0.00632, 0.0186, 0.00549, -0.0111, -0.00163, 0.00054, -0.000118, -0.000457, -0.000504, -0.000318, 2.04e-05, -0.000232, -0.000125, 9.63e-06, 0.000153),
    4: (-2431.0, -0.191, 0.102, 0.0234, -0.0537, 0.0255, 0.0741, -0.219, 0.0871, 0.00351, 0.00866, -0.00875, -0.00968, -0.0448, 0.000374, 0.0204, 0.131, 0.129, -0.112),
    6: (-861000000001.0, 0.106, -0.323, 0.0483, 0.0447, 0.132, -0.0554, -0.261, 0.509, -0.0169, -0.436, -0.579, -0.428, 0.054, 0.871, 0.587, 0.249, -0.318, -0.415),
    7: (-153.0, -0.269, 0.205, -0.0334, 0.00634, -0.028, 0.00338, 0.00463, -0.00324, 0.000875, 0.000566, 0.000313, 3.49e-05, -7.53e-05, -0.000146, -3.54e-06, -1.13e-06, 2.55e-06, 7.31e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.22, 1.21, 1.50869),  # 1
    (0.93, 1.81, None),
    (1.63, 1.52, 1.58362),
    (-4.0, 0.2, None),
    (0.0, 0.53, None),  # 5
    (-60.8, 1.94, 1.50869),
    (-3.1, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.66, None),  # 9
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
