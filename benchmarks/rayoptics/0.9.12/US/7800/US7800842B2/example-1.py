"""Camera lens, 3 elements, 3.84 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1142, 0.041923, 0.00028557, 0.044064, -0.09372),
    2: (0.0, 0.0022458, 0.045677, -0.12494, 0.0030487),
    3: (-2.9771, -0.048174, 0.10974, 0.013026, -0.21438),
    4: (0.0, -0.28309, 0.51797, -0.32829, 0.078158),
    5: (-4.8469, -0.11737, 0.064383, -0.014339, 0.00077508),
    6: (-1.1269, -0.12645, 0.025148, -0.0011578, -0.0003593),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.52, 0.64, 1.5247),  # 1
    (13.44, 0.69, None),
    (-2.04, 0.5, 1.607),
    (73.03, 0.35, None),
    (1.238, 1.04, 1.5247),  # 5
    (1.781, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.378, None),  # 8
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
