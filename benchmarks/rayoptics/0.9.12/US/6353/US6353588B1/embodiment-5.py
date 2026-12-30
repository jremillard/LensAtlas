"""Optical disc lens, 2 elements, 2.9001 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 413.0  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.001188866, 2.130272e-05, 1.426067e-06, -6.323625e-08),
    2: (-1.0, 0.002433003, -0.0001645419, 1.294952e-05, -1.124175e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.6335, 2.61, 1.603351),  # 1
    (-16.1719, 0.285, None),
    (1.212, 1.211, 1.758254),
    (0.703, 0.42, None),
    (0.0, 0.1, 1.537978),  # 5
    (0.0, 0.2423393, None),  # 6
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
out["bf_lens"] = None  # this program cannot calculate it
print(json.dumps(out))
