"""Miniature camera lens, 5 elements, 7.49 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.698, 0.03391, -0.00055, 0.00526, -0.00663, 0.00468, -0.00139, -0.00028, 0.00029, -6e-05),
    2: (-97.03, -0.09938, 0.2625, -0.4028, 0.4254, -0.316, 0.1616, -0.05406, 0.01061, -0.00093),
    3: (-24.48, -0.1503, 0.4271, -0.6716, 0.7275, -0.5529, 0.2949, -0.1063, 0.02343, -0.00237),
    4: (-2.977, -0.04358, 0.2542, -0.5028, 0.9245, -1.458, 1.72, -1.312, 0.5635, -0.1027),
    5: (34.88, -0.0692, 0.03791, 0.2522, -1.291, 3.045, -4.286, 3.581, -1.63, 0.3089),
    6: (-24.66, 0.0358, -0.01971, 0.1832, -0.4926, 0.7635, -0.7464, 0.4504, -0.1529, 0.02216),
    7: (-95.0, -0.03794, -0.1725, 0.442, -0.785, 0.9121, -0.6942, 0.3393, -0.09532, 0.0115),
    8: (55.5, -0.01017, -0.1946, 0.3857, -0.5255, 0.4673, -0.269, 0.09751, -0.01996, 0.00173),
    9: (-0.377, 0.09687, -0.2298, 0.3387, -0.3138, 0.1796, -0.0625, 0.01285, -0.00143, 7e-05),
    10: (-0.1802, 0.06085, -0.1541, 0.1824, -0.1311, 0.05862, -0.01626, 0.00267, -0.00022, 1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.78, 1.044, 1.54),  # 1
    (-24.116, 0.102, None),
    (13.56, 0.241, 1.66),
    (3.032, 1.59, None),
    (-7.066, 0.261, 1.54),  # 5
    (3.171, 0.57, None),
    (9.979, 0.464, 1.66),
    (-39.074, 0.657, None),
    (-3.237, 0.652, 1.54),
    (-2.936, 0.365, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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
