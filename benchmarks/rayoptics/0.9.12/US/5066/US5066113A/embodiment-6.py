"""Projection lens, 7 elements, 170.05 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.651e-07, -3.532e-11, -6.293e-15, 9e-19),
    6: (0.0, -1.407e-07, -3.285e-11, -2.883e-15, 1e-18),
    10: (-6.0, 1.374e-07, -1.864e-12, -1.644e-15, 7e-19),
    11: (4.0, 3.263e-07, 2.697e-12, 4.279e-15, -4e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (103.914, 20.0, 1.59142),  # 1
    (188.949, 6.0, None),
    (160.632, 8.5, 1.72311),
    (93.944, 12.4, None),
    (112.0, 19.5, 1.49354),  # 5
    (137.0, 46.5, None),
    (124.915, 38.0, 1.59142),
    (-110.052, 7.0, 1.76168),
    (-182.929, 21.5, None),
    (630.0, 19.0, 1.49354),  # 10
    (730.0, 53.5, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.4349),
    (0.0, 7.0, 1.53604),
    (0.0, -0.0006448313, None),  # 15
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
