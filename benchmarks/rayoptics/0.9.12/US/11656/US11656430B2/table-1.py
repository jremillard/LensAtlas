"""Miniature camera lens, 4 elements, 1.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0371, -0.033155, 0.10783, -0.77128, 2.7552, -5.7183, 7.0631, -5.1293, 2.0207, -0.33399),
    2: (-4.6364, -0.95211, 4.6407, -10.786, 12.474, -3.0152, -9.6926, 12.104, -5.8731, 1.0733),
    3: (9.5261, -1.0118, 4.672, -7.7344, -4.176, 40.346, -73.349, 65.7, -29.963, 5.5448),
    4: (77.141, -0.21324, 0.9789, -1.4979, 4.0577, -26.034, 86.376, -142.8, 117.3, -38.501),
    6: (-99.0, 0.46989, -1.8231, 6.5626, -17.914, 34.072, -43.455, 35.004, -16.022, 3.1663),
    7: (-62.9269, 0.030369, 0.22725, -1.4403, 4.9501, -11.24, 16.058, -14.072, 6.8823, -1.4208),
    8: (-29.8955, -1.1166, 1.6811, -5.1718, 18.842, -47.831, 73.937, -66.956, 32.401, -6.4139),
    9: (-5.4945, -0.67653, 0.88267, -0.67812, -0.047351, 0.70006, -0.76214, 0.42098, -0.12607, 0.016561),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3616, 1.0364, 1.546),  # 1
    (-2.3835, 0.0363, None),
    (-3.8733, 0.2385, 1.678),
    (7.9274, 0.0917, None),
    (0.0, 1.1403, None),  # 5
    (2.9102, 0.5148, 1.678),
    (6.4636, 1.517, None),
    (2.0325, 0.2385, 1.536),
    (0.777, 0.6152, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.7813, None),  # 11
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
