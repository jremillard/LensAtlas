"""Miniature camera lens, 9 elements, 7.357 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (19.86691, 3.445215e-06, -3.817675e-08, 1.182963e-10, -9.534673e-14),
    2: (-0.5281953, -6.442926e-05, -1.511598e-07, -1.345124e-09, -2.321608e-12),
    3: (-0.9160089, -7.025456e-06, 2.888502e-07, -1.031081e-09, 1.315692e-11),
    4: (8.59497, -6.274507e-05, 8.416746e-07, -5.715452e-09, 7.906733e-11),
    6: (0.1117947, -0.0001248868, 3.18383e-07, 8.261522e-09, -7.382921e-11),
    7: (0.9005434, -0.0001250503, 1.35387e-06, -7.315375e-09, 1.195825e-10),
    8: (0.2180481, 7.693388e-05, -1.710585e-06, 2.08831e-08, 4.244397e-11),
    9: (-50.0, -0.0001926452, 4.296803e-07, 5.043954e-09, 4.216277e-11),
    10: (41.80664, 8.685984e-05, -4.524145e-07, -5.767309e-09, -5.839831e-12),
    11: (-6.845659, 8.969345e-05, -8.047216e-07, -9.242761e-09, 2.822081e-11),
    12: (-41.64509, -6.872017e-05, -4.4579e-07, 5.930461e-09, -8.580317e-11),
    13: (50.0, 7.120534e-06, 4.765182e-07, -9.886153e-09, -5.276553e-11),
    14: (-0.0468011, -6.102086e-05, -2.292008e-06, 2.03155e-08, -2.6275e-10),
    15: (-7.826917, -0.0002629936, 8.008647e-08, -1.691147e-09, 4.11434e-11),
    16: (-27.1594, -0.0001246684, -2.046634e-06, 1.381005e-08, 2.459707e-10),
    17: (37.70944, 0.0002710741, 3.638254e-06, -8.492884e-08, 9.92061e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (149.2454576, 4.001, 1.544),  # 1
    (8.694486638, 18.047, None),
    (19.19098407, 10.0, 1.661),
    (28.92532783, 5.536, None),
    (0.0, 1.259, None),  # 5
    (16.81939528, 9.042, 1.544),
    (-14.89483591, 0.145, None),
    (-12.37939063, 1.525, 1.661),
    (161.6615218, 0.084, None),
    (-163.347088, 4.447, 1.544),  # 10
    (-10.37943203, 0.05, None),
    (60.01492715, 0.364, 1.544),
    (170.8702429, 0.05, None),
    (10.39138989, 4.211, 1.544),
    (8.193541607, 2.769, None),  # 15
    (20.58579661, 2.174, 1.585),
    (45.87539651, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 5.605, None),
    (0.0, -0.011, None),  # 20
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
