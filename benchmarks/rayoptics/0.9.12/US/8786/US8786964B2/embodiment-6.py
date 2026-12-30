"""Miniature camera lens, 3 elements, 2.34 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.079435, -0.096151, 3.1435, -14.301, 33.932, -0.031789, 0.0, 0.0),
    2: (-16.238, 0.38576, 0.81528, -14.234, 72.528, -0.00053673, 0.0, 0.0),
    4: (-28.819, -0.43727, 0.49101, -8.4982, -10.043, -26.952, 0.0, 0.0),
    5: (-1.0, 0.087719, 1.7864, -3.7696, -10.325, 34.745, 0.0, 0.0),
    6: (-1.0, -0.55425, 0.44479, -0.94161, -1.8466, 0.85416, -13.142, -58.522),
    7: (-21.17, -0.12229, -0.025577, -0.11904, 0.11731, -0.024475, -0.036674, 0.012697),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.722, 0.435, 1.544),  # 1
    (7.773, 0.022, None),
    (0.0, 0.11, None),
    (-1.883, 0.508, 1.64),
    (21.213, 0.144, None),  # 5
    (-100.0, 0.98, 1.544),
    (7.546, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.19, None),  # 9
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
