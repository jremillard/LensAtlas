"""Camera lens, 10 elements, 28.25 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.271e-06, -4.8022e-08, 4.0963e-10, -1.2681e-12),
    5: (0.0, -3.2015e-05, -1.6426e-07, 5.6575e-10, -5.2037e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (41.3997, 3.2, 1.617),  # 1
    (14.7518, 7.344, None),
    (21.6666, 7.11, 1.6668),
    (35.1779, 3.117, None),
    (40.7851, 4.192, 1.795),  # 5
    (-18.7082, 1.2, 1.62045),
    (10.2699, 3.974, 1.497),
    (62.8082, 0.808, None),
    (0.0, 0.583, None),
    (-212.1168, 1.5, 1.58313),  # 10
    (14.33, 4.556, 1.741),
    (-19.3044, 0.15, None),
    (-67.0967, 1.0, 1.6727),
    (52.4027, 1.982, 1.7725),
    (-304.9685, 14.384, None),  # 15
    (-11.5442, 1.2, 1.6583),
    (-18.3544, 9.749316, None),  # 17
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
