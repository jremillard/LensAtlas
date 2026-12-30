"""Camera lens, 6 elements, 12.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.311521, -0.000677991, -8.4e-05, -4e-06, -1e-06, -1.34152e-07, -1.28377e-08, 4.56556e-10, 5.57648e-10, -1.17662e-12),
    2: (0.0, 0.000527692, -1.6e-05, -1e-05, -1e-06, -1.7379e-07, -2.28071e-08, -2.00434e-09, 6.03004e-10, 7.64694e-10),
    3: (-99.0, 0.000268057, 1.3e-05, 4e-06, 8.70178e-08, 1.6795e-08, -8.56035e-09, -4.61763e-09, -5.6067e-10, 6.7554e-10),
    4: (1.79769, -0.000822489, -0.000186399, -3.3e-05, -2e-06, 2.41106e-07, 9.69663e-08, 2.915e-08, 3.05219e-09, -4.86986e-09),
    5: (0.0, 5.3e-05, 4.5e-05, 1.5e-05, 1e-06, -1.6865e-07, -1.07104e-07, -1.28501e-08, 9.37681e-09, 1.14398e-08),
    6: (-0.741882, 0.000577817, 0.000133372, 2.4e-05, 4e-06, 1e-06, -1.33081e-07, -4.56002e-08, -8.14018e-10, 1.45778e-08),
    7: (0.0, 0.00351289, 0.000281163, -0.000170868, -1.4e-05, 6e-06, -1e-06, 6e-06, -2.08084e-07, -1e-06),
    8: (0.0, -0.00245487, -0.000360414, -0.00015103, 9e-05, 2.1e-05, 3.7e-05, 7e-06, -2e-06, -1e-06),
    9: (1.18607, 0.0002526, 6.3e-05, 0.000112414, 0.000589574, -2.9e-05, -6e-06, 1.1e-05, 5e-06, -2e-06),
    10: (-99.0, -0.00134585, -0.00184871, -0.000361649, -3e-06, -3.5e-05, 3e-06, 1e-06, -1e-06, -2e-06),
    11: (5.70096, -0.0064813, -0.00176403, -0.000386104, -0.00010957, 1.8e-05, 9e-06, -6e-06, -2e-06, 1e-06),
    12: (0.0, -0.00724755, -0.000553805, 8.16463e-05, -0.000108527, 4.64652e-05, 2.5393e-07, -1.55579e-06, -5.59015e-07, 1.72537e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.6214, 1.7584, 1.537),  # 1
    (-65.8406, 0.3912, None),
    (-896.5516, 0.6866, 1.644),
    (6.1334, 0.6511, None),
    (189.2006, 0.8557, 1.537),  # 5
    (-5.2927, 1.3993, None),
    (22.2582, 1.2, 1.667),
    (-10.6872, 0.2146, None),
    (-5.0157, 0.6542, 1.57),
    (182.4601, 0.448, None),  # 10
    (-4.2046, 0.8604, 1.644),
    (-10.5748, 3.0, None),
    (0.0, 0.1577, 1.517),
    (0.0, 0.508, None),  # 14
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
