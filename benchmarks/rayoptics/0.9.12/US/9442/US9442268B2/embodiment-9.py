"""Miniature camera lens, 3 elements, 1.83 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.41142, -0.40899, 5.4582, -97.52, 656.17, -1838.4, 0.0, 0.0),
    3: (52.284, -0.81136, -1.8293, 7.4055, -176.0, 270.93, 0.0, 0.0),
    4: (0.62356, -0.51432, -2.7257, 105.4, -408.29, -27.289, 0.0, 0.0),
    5: (2.638, -0.67133, 9.5694, -8.8113, 119.17, -343.71, 405.88, 0.0),
    6: (-2.7816, -2.1942, 4.7232, -7.0657, 6.638, -2.555, 0.0, 0.0),
    7: (-4.0543, -1.1362, 1.9954, -2.6424, 1.5444, 0.56994, -1.4095, 0.61092),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.08, None),  # 1
    (0.727, 0.36, 1.544),
    (5.739, 0.192, None),
    (-0.716, 0.23, 1.64),
    (-1.002, 0.31, None),  # 5
    (0.833, 0.315, 1.544),
    (0.682, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.322, None),  # 9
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
print(json.dumps(out))
