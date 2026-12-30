"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.2023, -0.022305, 0.052369, -0.027263, 0.0094663),
    5: (-88.7312, 0.022077, -0.019979, 0.0040561, 0.0),
    6: (268.9032, 0.063212, -0.03677, 0.0085052, 0.0),
    7: (-1.1428, 0.023346, -0.0070393, 0.0026723, 0.00033657),
    8: (-2.3742, -0.028446, -0.0022614, 0.0012522, -8.3678e-05),
    9: (-2.3018, -0.041581, 0.0057947, -0.00068801, 5.1911e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.0587, 0.8585, 1.60311),
    (-10.6981, 0.3951, None),
    (-3.1654, 0.6, 1.57268),
    (5.4377, 0.2033, None),  # 5
    (-27.6495, 1.0398, 1.50913),
    (-2.2615, 0.2, None),
    (1.7649, 0.8, 1.50913),
    (1.5213, 1.5351, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.5182, None),  # 11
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
