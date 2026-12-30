"""Projection television lens, 8 lenses, f = 225.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.736694, -7.91112e-09, 2.87087e-12, 4.96284e-16, -3.91706e-20),
    4: (-5.0, 2.83023e-08, 3.30232e-12, 7.43532e-16, -5.32813e-20),
    12: (-5.0, -2.90845e-07, -2.16409e-11, 1.12558e-16, -2.83383e-19),
    13: (-5.0, -2.46459e-07, -2.37884e-11, 4.72641e-16, -1.17214e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (165.9064, 39.700202, 1.59149),  # 1
    (895.79799, 2.205591, None),
    (298.5053, 12.0, 1.49413),
    (447.97399, 24.895314, None),
    (-2199.11714, 7.36588, 1.62421),  # 5
    (144.77114, 31.62508, None),
    (188.38406, 42.021223, 1.59149),
    (-279.03809, 7.36588, 1.62421),
    (1266.99646, 10.580608, None),
    (278.07027, 40.0, 1.59149),  # 10
    (-339.43167, 86.683878, None),
    (-2258.5105, 14.460738, 1.49413),
    (-929.30464, 35.56828, None),
    (-120.0091, 6.388897, 1.62421),
    (0.0, 15.0, 1.40186),  # 15
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 17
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
