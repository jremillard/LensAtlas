"""Wide-angle lens, 5 elements, 20.05 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.2473e-05, -1.8729e-09, 4.3622e-11, 3.1518e-14),
    8: (0.0, 0.00010234, 2.4585e-07, -2.8007e-08, 9.4508e-10),
    10: (0.0, -1.0922e-05, 6.7658e-08, -2.4908e-09, 1.38e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.8162, 1.9, 1.62045),  # 1
    (11.4888, 9.506, None),
    (72.1434, 2.5, 1.6968),
    (-94.997, 9.54, None),
    (0.0, 1.54, None),  # 5
    (9.7367, 2.053, 1.80518),
    (7.0012, 3.192, 1.48749),
    (-23.4907, 10.77, None),
    (-7.0641, 2.0, 1.68893),
    (-15.9356, 7.016958, None),  # 10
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
