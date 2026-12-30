"""Wide-angle projection lens with even light, 48.2 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.5788e-06, 6.0309e-09, -4.9866e-10, 4.3888e-12, -1.6401e-14, 2.0365e-17),
    2: (0.0, -2.2403e-05, -6.0794e-08, -1.0916e-09, -6.8738e-12, -3.652e-14, -3.4102e-16),
    4: (0.0, -9.7469e-06, -1.3167e-07, 8.6263e-10, 9.1896e-12, 2.0544e-15, 1.0921e-16),
    5: (0.0, -2.3516e-06, -4.7123e-08, 4.9286e-10, -4.2291e-12, 1.5942e-14, -2.6909e-17),
    8: (0.0, -1.4926e-06, -8.6105e-10, 7.8499e-15, 6.1834e-17, 1.2293e-20, -3.7025e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.7759, 9.5508, 1.49378),  # 1
    (12.1386, 8.6592, None),
    (0.0, 10.784, None),
    (-17.5982, 9.5508, 1.49378),
    (-19.4379, 10.0, None),  # 5
    (161.5086, 21.0, 1.811),
    (-71.6542, 14.6401, None),
    (-570.3546, 12.0, 1.49378),
    (-66.3227, 32.4526, None),
    (0.0, 7.5, 1.52458),  # 10
    (0.0, -0.0023, None),  # 11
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
