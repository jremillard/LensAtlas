"""Projection television lens, 107.947 mm F/1.15, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (19486.2, -8.92777e-09, 1.24915e-12, -1.63183e-15, 7.66087e-20),
    2: (171.83, 8.53453e-08, 1.90773e-11, -4.03086e-15, 3.42392e-19),
    3: (-0.0994145, -1.25888e-07, 3.58961e-11, -1.61421e-14, 2.25431e-18),
    4: (-1014.5, 5.12807e-07, 2.0909e-13, 3.33912e-15, 2.10826e-18),
    7: (-0.16264, -3.68723e-06, 2.97716e-09, -1.72839e-12, 2.25205e-16),
    8: (-153904.0, -6.93351e-07, 9.27006e-10, -3.94031e-13, 6.08675e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16398.1, 5.0, 1.49383),  # 1
    (1137.444, 112.0, None),
    (66.306, 25.7, 1.49383),
    (862.016, 11.15, None),
    (244.021, 13.79, 1.59143),  # 5
    (-216.833, 52.71, None),
    (-55.657, 4.0, 1.49383),
    (2160.371, 24.97, None),
    (0.0, 11.3, 1.50701),  # 9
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
