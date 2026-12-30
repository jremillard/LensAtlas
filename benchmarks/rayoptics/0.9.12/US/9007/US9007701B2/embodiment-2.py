"""Miniature camera lens, 3 elements, 1.66 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.0659558, -0.207534, -4.79786, 19.8405, -31.6355, -6.88757, 0.0),
    2: (0.0, 0.211554, -4.55336, 33.3125, -177.722, 2.91273e-05, 0.0, 0.0),
    4: (-1.0, 0.0351833, 1.42755, -23.2877, 105.266, 2.9125e-05, 0.0, 0.0),
    5: (-1.0, -0.383937, 2.58638, -15.1992, 32.9019, -25.7894, -0.760266, 0.0),
    7: (-12.6548, -0.0110423, -1.18052, 1.18837, 11.8758, -50.0173, -10.4396, 162.333),
    8: (-1.0, -2.0483, 6.48125, -15.9166, 21.1496, -13.9605, 6.03024, 3.02879),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.731593, 0.262, 1.64),  # 1
    (0.443276, 0.237, None),
    (0.0, 0.0, None),
    (1.993817, 0.928, 1.544),
    (-0.573148, -0.009, None),  # 5
    (0.0, 0.039, None),
    (0.951903, 0.23, 1.64),
    (0.542003, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.408, None),  # 10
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
