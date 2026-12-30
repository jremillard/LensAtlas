"""Miniature camera lens, 3 elements, 2.25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.422, 1.1708, -6.394, 30.929, -125.41, 334.24, -517.55, 336.48),
    2: (71.461, -0.26386, -1.546, 24.915, -272.4, 1556.2, -4484.8, 5134.9),
    4: (0.88254, -0.434, 2.9404, -21.44, 159.4, -620.45, 1353.5, -1336.0),
    5: (-21.236, -1.9134, 8.8152, -34.941, 109.78, -217.57, 250.71, -127.83),
    6: (-4.2382, -0.67362, 0.50868, 0.11691, -0.49, 0.3452, -0.094615, 0.0072669),
    7: (-1.4632, -1.081, 1.4832, -1.5239, 1.0849, -0.49808, 0.12788, -0.013492),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.22155, 0.438, 1.5441),  # 1
    (-19.97764, 0.01, None),
    (0.0, 0.368, None),
    (-1.0058, 0.426, 1.6398),
    (-1.40181, 0.321, None),  # 5
    (0.76022, 0.344, 1.5441),
    (0.71509, 0.255, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.53, None),  # 9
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
