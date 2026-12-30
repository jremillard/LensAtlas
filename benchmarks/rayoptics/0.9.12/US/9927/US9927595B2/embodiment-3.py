"""Miniature camera lens, 5 elements, 2.773 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.472266, -0.0183261, -0.0873144, 0.207263, -0.0732316, -1.04099, 0.656942, 0.406723),
    2: (-5.44952, 0.10794, 0.05409, -0.583754, 0.33564, 0.0, 0.0, 0.0),
    4: (-76.9794, 0.02378, 0.619147, -2.12998, 2.11097, -0.267839, 0.0, 0.0),
    5: (-6.48306, 0.0489782, 0.536426, -1.25994, 0.519101, 1.52614, -2.08532, 0.723775),
    6: (-21.813, -0.136236, 0.140198, -0.0574019, 0.232518, 0.521208, -0.50984, -0.0811985),
    7: (-2.1197, -0.13056, 0.0127812, -0.165892, 0.198974, 0.393661, -0.47343, 0.557866),
    8: (0.0, -0.00506452, -0.0193551, 0.0606798, -0.144361, -0.00145152, 0.0694533, -0.0115955),
    9: (-4.10594, -0.175383, 0.296061, -0.152665, 0.00492625, 0.0216895, -0.00206232, -0.00323406),
    10: (0.0, -0.117324, 0.0390764, 0.00229827, -0.00146364, -4.6929e-05, 5.02088e-05, -1.97339e-05),
    11: (-7.69069, -0.114763, 0.0494443, -0.0178088, 0.00264939, -0.00013555, 8.69419e-07, 2.83335e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5482, 0.365, 1.544),  # 1
    (-4.76373, 0.02, None),
    (0.0, 0.03, None),
    (3.13608, 0.2, 1.636),
    (1.13344, 0.265, None),  # 5
    (4.79957, 0.322, 1.544),
    (-11.41386, 0.455, None),
    (-2.9538, 0.44, 1.544),
    (-0.80249, 0.263, None),
    (-7.67356, 0.302, 1.544),  # 10
    (0.92807, 0.402, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.247, None),  # 13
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
