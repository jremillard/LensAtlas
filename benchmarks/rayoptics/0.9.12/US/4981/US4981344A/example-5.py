"""Symmetric wide-angle copying lens, 140 mm F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1643e-08, -7.0937e-12, -9.6721e-15, 1.0735e-16, 0.0),
    2: (0.0, 6.5283e-19, 2.943e-19, 4.1994e-20, 4.422e-17, 2.0208e-19),
    16: (0.0, -6.5283e-19, -2.943e-19, -4.1994e-20, -4.422e-17, -2.0208e-19),
    17: (0.0, 3.1643e-08, 7.0937e-12, 9.6721e-15, -1.0735e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-375.697, 2.5, 1.584),  # 1
    (295.734, 0.6, None),
    (30.758, 7.338, 1.762),
    (55.308, 1.3, None),
    (39.296, 2.456, 1.683),  # 5
    (23.329, 2.765, None),
    (66.366, 3.426, 1.72),
    (146.95, 5.268, None),
    (0.0, 5.268, None),
    (-146.95, 3.426, 1.72),  # 10
    (-66.366, 2.765, None),
    (-23.329, 2.456, 1.683),
    (-39.296, 1.3, None),
    (-55.308, 7.338, 1.762),
    (-30.758, 0.6, None),  # 15
    (-295.734, 2.5, 1.584),
    (375.697, 256.246, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
