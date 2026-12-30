"""Miniature camera lens, 3 elements, 3.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1722, 0.01013, 0.031592, -0.059786, 0.058256, 1.3141, -6.1681, 12.893, -13.136, 5.4189),
    2: (10.4413, 0.014527, -0.081497, 0.7928, -5.0532, 19.699, -48.443, 73.027, -61.545, 22.386),
    3: (-94.1421, -0.8232, 7.6169, -82.851, 721.91, -4730.3, 20741.0, -55860.0, 80920.0, -45940.0),
    4: (-99.0, 0.46484, 0.68695, -16.727, 194.14, -1476.6, 7150.4, -21210.0, 35033.0, -24621.0),
    5: (-34.0553, 0.037363, -0.1689, 1.5377, -7.3089, 21.522, -38.487, 40.585, -23.16, 5.5097),
    6: (-99.0, -0.05214, -0.15707, 0.73896, -2.5958, 5.6549, -7.3791, 5.5833, -2.2318, 0.36138),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.975, 0.6147, 1.53),  # 1
    (3.1253, 0.7123, None),
    (-2.3178, 0.24, 1.62),
    (0.0, 0.6034, None),
    (-5.6195, 0.3126, 1.53),  # 5
    (0.0, 0.4075, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4043, None),  # 8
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
