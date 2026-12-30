"""Camera lens, 4 elements, 4.65 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (84.3399, -0.073588, -0.026121, -0.069064, 0.0, 0.0),
    2: (0.27273, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.8031, 0.083941, 0.0071412, 0.0027702, 0.0, 0.0),
    4: (-87.9412, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-61.3808, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.09641, -0.046894, 0.024428, -0.0041873, 0.00019848, 2.373e-05),
    7: (2.91078, -0.037084, 0.0042812, -0.0011032, 0.0001301, -3.0742e-05),
    8: (-13.8677, -0.032755, 0.004261, -0.00043907, -7.2594e-06, 1.9929e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.958, 1.29, 1.5318),  # 1
    (-1.561, 0.68, None),
    (-0.936, 0.65, 1.583),
    (-3.276, 0.13, None),
    (-2.812, 1.06, 1.5318),  # 5
    (-1.418, 0.1, None),
    (5.234, 1.2, 1.5318),
    (2.997, 0.6, None),
    (0.0, 0.47, 1.5488),
    (0.0, 0.2, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.822, None),  # 12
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
