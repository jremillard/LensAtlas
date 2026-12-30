"""Optical disc lens or collimator, 3 elements, 3.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635000.0  # nm
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.000308265, -0.00193069, 0.00412143, -0.00229694, 0.0, 0.000251949, 0.0, -1.58482e-05),
    3: (-0.83962, 0.0, 0.0044559, 0.0, 0.0002384, 0.0, 6.6596e-06, 0.0, -7.7995e-06),
    4: (-17.696, 0.0, 0.009968, 0.0, -0.0044437, 0.0, 0.00092652, 0.0, -8.1284e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.49005),  # 1
    (0.0, 1.0, None),
    (2.062, 2.6, 1.49005),
    (-5.078, 1.61, None),
    (0.0, 0.6, 1.58),  # 5
    (0.0, 0.0, None),  # 6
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
