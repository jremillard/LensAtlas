"""Miniature camera lens, 6 elements, 2.65 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-25.499, -0.080964, 0.07943, -0.10736, -1.4677, 3.7323, -2.7113),
    2: (0.74238, -0.51886, 0.74932, -1.3842, 0.64767, 0.42108, -0.39048),
    4: (-1.901, -0.26405, 0.62672, -1.1857, -0.63049, 3.6998, -3.3184),
    5: (3.0, -0.33119, 0.2651, -0.39701, 0.27648, -0.26091, 0.061624),
    6: (-5.4738, -0.18193, -0.073299, -0.072506, -0.068043, 0.21137, -0.052655),
    7: (-30.0, -0.010934, -0.23503, -0.0024757, -0.0013548, 0.068763, -0.0069943),
    8: (-1.1164, 0.44428, -0.78722, 1.0795, -1.0099, 0.57929, -0.13975),
    9: (0.098599, 0.15023, -0.2357, 0.34318, -0.2547, 0.10088, -0.017744),
    10: (-9.3158, -0.19073, 0.19809, -0.10799, 0.011991, 0.006983, -0.0024603),
    11: (-3.9561, -0.05217, -0.013589, 0.10671, -0.084598, 0.025655, -0.0025662),
    12: (-17.986, -0.1394, 0.042326, -0.0052748, 0.00022145, 2.1452e-05, -1.7359e-05),
    13: (-3.8861, -0.087255, 0.029963, -0.0067074, 0.00081031, -4.2624e-05, -1.1602e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.355, 0.22, 1.583),  # 1
    (1.562, 0.095, None),
    (0.0, 0.015, None),
    (1.82, 0.466, 1.53),
    (-13.839, 0.233, None),  # 5
    (1.984, 0.357, 1.543),
    (6.983, 0.344, None),
    (-0.793, 0.271, 1.632),
    (-1.879, 0.055, None),
    (3.206, 0.779, 1.514),  # 10
    (-0.928, 0.035, None),
    (1.984, 0.458, 1.543),
    (0.663, 0.68, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.126, None),  # 15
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
