"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0542, -0.00647, 0.00894, -0.0112),
    3: (0.0, -0.0374, 0.0281, -0.0138, 0.00756),
    4: (0.0, -0.00235, 0.0123, -0.0244, -0.00317),
    5: (0.0, -0.0476, -0.0167, 0.0111, -0.0101),
    6: (0.0, -0.0517, 0.0107, 0.00424, 0.0124),
    7: (0.0, -0.0277, -0.00649, -0.0115, 0.00618),
    8: (0.0, -0.0201, -0.00516, 0.00827, -0.00912),
    9: (0.0, -0.0788, 0.0409, -0.0046, 0.000917),
    10: (0.0, -0.0975, 0.0307, -0.0193, 0.00323),
    11: (0.0, 0.0885, -0.0333, 0.00816, -0.00178),
    12: (0.0, 0.057, -0.0604, 0.0317, -0.00638),
    13: (0.0, -0.0934, 0.0178, -0.00238, 8.48e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (7.298, 0.3, 1.611),
    (8.599, 0.05, None),
    (3.054, 0.762, 1.544),
    (-2.459, 0.293, None),  # 5
    (-2.119, 0.3, 1.63),
    (-17.09, 0.381, None),
    (-17.285, 0.303, 1.64),
    (-17.793, 0.284, None),
    (7.126, 0.915, 1.547),  # 10
    (-1.786, 0.412, None),
    (-1.78, 0.3, 1.512),
    (2.904, 0.3, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.6, None),  # 15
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
