"""Miniature camera lens, 4 elements, 1.78 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.6391, 0.059227, -0.51047, 10.064, -69.246, 261.02, -587.98, 783.78, -569.19, 171.64),
    3: (-25.2677, 0.59878, -7.9692, 46.585, -176.77, 440.39, -711.4, 711.47, -398.34, 94.338),
    4: (-5.1297, -0.27231, 0.50512, -7.824, 35.799, -100.03, 180.26, -203.17, 127.74, -33.072),
    5: (-30.2415, 1.0279, -4.6251, 12.796, -28.771, 50.656, -63.759, 50.755, -22.284, 4.0722),
    6: (-99.0, 0.023215, 1.0923, -6.8997, 24.556, -56.248, 83.827, -77.512, 39.787, -8.5677),
    7: (-76.3521, -3.0912, 13.425, -44.516, 107.54, -180.1, 199.9, -137.55, 52.17, -8.1419),
    8: (-4.9727, 1.0565, -5.3786, 14.552, -29.684, 45.192, -48.154, 33.073, -12.976, 2.1926),
    9: (-0.8635, 1.0946, -6.7129, 16.618, -25.851, 26.631, -18.153, 7.876, -1.9704, 0.21627),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0582, None),  # 1
    (1.4305, 0.2169, 1.53),
    (1.1587, 0.1109, None),
    (1.0213, 0.4204, 1.63),
    (1.4049, 0.2402, None),  # 5
    (50.0, 0.5207, 1.53),
    (1.4017, 0.0808, None),
    (0.4533, 0.3368, 1.63),
    (0.955, 0.3526, None),
    (0.0, 0.22, 1.51),  # 10
    (0.0, 0.4706, None),  # 11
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
