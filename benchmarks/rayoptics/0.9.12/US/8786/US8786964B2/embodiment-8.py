"""Miniature camera lens, 3 elements, 2.06 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.44223, -0.14804, 1.4145, -12.323, 28.868, -122.68, 0.0, 0.0),
    3: (-26.268, -0.8898, -5.9142, 35.046, -56.498, -186.18, 0.0, 0.0),
    4: (10.11, -1.5531, 4.1683, -15.265, 265.62, -888.22, 0.0, 0.0),
    5: (-1.0, -0.52522, 3.2099, 8.1121, 64.975, -148.15, 0.0, 0.0),
    6: (-1.0, -1.086, -3.0205, 21.885, -92.143, 191.58, -455.09, 648.47),
    7: (-4.9918, -0.4123, 0.1981, -0.15163, 0.025241, -0.049244, 0.032158, -0.0046092),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.071, None),  # 1
    (0.73, 0.352, 1.542),
    (3.299, 0.092, None),
    (-10.877, 0.2, 1.65),
    (0.0, 0.369, None),  # 5
    (-26.455, 0.72, 1.544),
    (2.035, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.202, None),  # 9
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
