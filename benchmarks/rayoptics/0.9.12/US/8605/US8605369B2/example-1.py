"""Projection lens, 13 elements, 7.01 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 2.1654049e-05, -1.7123811e-08, 6.8269893e-12, -5.6946563e-15, 1.471007e-17, -1.5087722e-20, 5.3163673e-24),
    2: (0.0, -2.4879703e-05, 1.3178559e-07, -7.1056829e-11, -8.0353617e-13, 9.1321857e-16, 7.7608282e-19, -1.2353027e-21),
    5: (0.0, -0.00018895388, 3.8202434e-07, -1.782508e-09, 5.2767848e-12, 5.6308458e-15, 1.4484761e-17, -3.4293024e-19),
    6: (0.0, -9.3106332e-05, -4.5099436e-07, 4.6854112e-09, -8.6371934e-13, 1.8972789e-14, 5.2651015e-16, -3.8960328e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-119.5143, 5.126748, 1.525279),  # 1
    (23.87856, 12.73868, None),
    (50.26009, 1.864574, 1.744001),
    (19.31296, 3.596751, None),
    (16.38402, 2.306044, 1.531131),  # 5
    (10.06345, 6.10837, None),
    (-298.061, 3.792252, 1.772487),
    (25.49962, 4.537637, None),
    (44.00633, 5.525943, 1.72825),
    (-54.79348, 0.8464487, None),  # 10
    (-439.6833, 5.326233, 1.516798),
    (-84.18804, 1.772943, None),
    (-582.5401, 5.573058, 1.487489),
    (-47.16525, 7.384164, None),
    (26.76838, 6.738165, 1.625886),  # 15
    (-9.901512, 1.317118, 1.834),
    (19.78821, 0.4918053, None),
    (15.61624, 3.737973, 1.51742),
    (-13.49637, 0.6368761, None),
    (28.79612, 3.746964, 1.496997),  # 20
    (-9.470331, 0.8224026, 1.701542),
    (15.24539, 0.4093521, None),
    (18.64409, 3.171194, 1.487489),
    (-17.80329, 21.09532, None),
    (0.0, 1.05, 1.516798),  # 25
    (0.0, 1.1, None),  # 26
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
