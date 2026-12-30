"""Miniature camera lens, 5 elements, 4.317 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-74.992, 0.083439, -0.29313, 0.72916, -1.6636, 2.7132, -2.9629, 2.0278, -0.78053, 0.12797),
    4: (-101.08, -0.024942, -0.11957, 0.40622, -1.1011, 1.8512, -1.9335, 1.2155, -0.41923, 0.060402),
    5: (-5.6744, -0.56592, 0.99427, -1.4148, 1.5857, -1.1982, 0.57612, -0.16515, 0.024344, -0.0012128),
    6: (-6.7955, -0.32717, 0.45283, -0.48649, 0.42923, -0.25611, 0.098035, -0.023048, 0.0029659, -0.00015157),
    9: (-7.3418, 0.024001, -0.045053, 0.024771, -0.0084621, 0.0018752, -0.00026889, 2.4221e-05, -1.2587e-06, 2.7676e-08),
    10: (-1.9009, -0.051988, 0.0090438, -0.00012767, -0.00040945, 0.00010895, -1.3886e-05, 9.6943e-07, -3.7896e-08, 7.415e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.843, 0.255, 1.703),  # 1
    (35.256, 0.15, None),
    (4.415, 0.249, 1.6613),
    (10.167, 1.301, None),
    (-0.995, 0.317, 1.6613),  # 5
    (-1.268, 0.066, None),
    (34.371, 1.154, 1.7958),
    (-4.429, 0.648, None),
    (1.942, 0.488, 1.537),
    (1.5, 0.669, None),  # 10
    (0.0, 0.4, 1.5233),
    (0.0, 0.475, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.33359, None),  # 14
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
