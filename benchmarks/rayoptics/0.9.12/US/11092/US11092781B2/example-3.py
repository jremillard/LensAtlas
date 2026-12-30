"""Miniature camera lens, 4 elements, 2.1 mm, f/1.322. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, -0.00538, 0.13325, -1.29685, 2.05225, -1.36708),
    4: (-1.0, -0.13915, -0.59615, 3.09691, -4.37609, 2.11171),
    5: (-1.0, 0.23165, -1.38669, 10.26877, -23.4953, 23.5433),
    6: (-1.82226, 0.20244, -0.61768, 1.67688, -3.47853, 2.51798),
    7: (-5.15824, -0.23833, -0.91518, 4.20026, -6.60408, 3.18797),
    9: (-5.32059, -0.49449, 0.88575, -0.83834, 0.37631, -0.067),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.102, None),  # 1
    (0.964, 0.694, 1.526),
    (2.477, 0.203, None),
    (-4.013, 0.185, 1.613),
    (-2.653, 0.243, None),  # 5
    (-1.153, 0.5, 1.535),
    (-0.467, 0.1, None),
    (1.466, 0.148, 1.535),
    (0.428, 0.5, None),
    (0.0, 0.107, 1.508),  # 10
    (0.0, 0.1, None),  # 11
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
