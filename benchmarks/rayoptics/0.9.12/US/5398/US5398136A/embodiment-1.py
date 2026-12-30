"""Camera lens, 5 elements, 24.3 mm, f/3.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.053, 0.00062583, 2.5669e-05, -2.7096e-07, 1.6181e-08, -2.8044e-13),
    9: (1.1464, 1.9285e-05, -5.8527e-06, 1.3369e-07, -2.0682e-09, -6.0702e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.76, 0.8, 1.67339),  # 1
    (24.698, 0.1, None),
    (7.753, 3.1, 1.801),
    (-103.911, 0.5, None),
    (85.119, 1.0, 1.64769),  # 5
    (23.151, 1.0, None),
    (0.0, 2.6, None),
    (-124.403, 2.5, 1.801),
    (-17.443, 4.6, None),
    (-7.407, 1.8, 1.57616),  # 10
    (-23.877, 8.974964, None),  # 11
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
