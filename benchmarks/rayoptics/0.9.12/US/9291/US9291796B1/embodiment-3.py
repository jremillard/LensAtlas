"""Miniature camera lens, 4 elements, 2.466 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-28.5, 1.46, -6.93, 22.5, -38.4, 23.3, 0.0),
    2: (-59.3, -0.281, -1.28, 7.1, -12.2, 5.6, 0.0),
    3: (54.5, -0.318, -1.73, 9.06, -14.6, 7.22, 0.0),
    4: (3.28, 0.0837, -0.819, 2.85, -3.27, 1.33, 0.0),
    5: (6.83, 0.292, -0.422, 0.688, -0.63, 0.284, 0.0),
    6: (-4.39, -0.242, 0.349, -0.394, 0.418, -0.166, 0.0),
    7: (-0.498, -0.371, 0.136, 0.0047, -0.0108, 0.00155, -1.39e-05),
    8: (-4.79, -0.172, 0.0768, -0.0246, 0.00365, -0.000129, -2.37e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2931, 0.466, 1.545),  # 1
    (9.63023, 0.046, None),
    (5.41138, 0.24, 1.651),
    (2.35484, 0.385, None),
    (-2.70416, 0.602, 1.545),  # 5
    (-0.69407, 0.102, None),
    (2.21374, 0.351, 1.545),
    (0.61316, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.459, None),  # 10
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
