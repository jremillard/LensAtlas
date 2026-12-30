"""Miniature camera lens, 3 elements, 2.32 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.10746, -0.18523, 3.4838, -17.857, 31.795, -0.031247, 0.0, 0.0),
    3: (0.025295, -0.14478, 0.43885, -3.8654, -96.032, 5.2353e-08, 0.0, 0.0),
    4: (-21.909, -0.75315, -3.2259, 13.873, 62.91, -1534.4, 0.0, 0.0),
    5: (-1.0, -0.40844, 2.6321, -0.1861, -9.123, 22.304, 0.0, 0.0),
    6: (-1.0, -1.0472, 1.0981, -0.34583, -0.88034, -0.16604, 9.6387, 23.339),
    7: (-2.4052, -0.29807, 0.20817, -0.27093, 0.13623, 0.012179, -0.036405, 0.0074516),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.121, None),  # 1
    (0.686, 0.447, 1.544),
    (3.288, 0.153, None),
    (-2.324, 0.357, 1.64),
    (38.986, 0.166, None),  # 5
    (-81.037, 0.944, 1.544),
    (2.887, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.164, None),  # 9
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
