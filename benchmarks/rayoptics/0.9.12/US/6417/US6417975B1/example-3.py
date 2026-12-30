"""Camera lens, 5 elements, 4.75 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0034597, -0.0002903, 1.3266e-05, -2.4941e-07),
    2: (0.0, 0.0026461, -0.00039182, -3.8071e-05, 0.0),
    6: (0.0, 0.00055997, 4.1246e-05, 2.2329e-05, 0.0),
    7: (0.0, 0.0038136, 0.00014206, 1.7258e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.753, 1.684, 1.5251),  # 1
    (3.061, 3.764, None),
    (8.337, 2.028, 1.7725),
    (-14.877, 2.368, None),
    (0.0, 1.524, None),  # 5
    (-51.018, 1.858, 1.5251),
    (-5.136, 0.672, None),
    (-8.525, 0.75, 1.7985),
    (9.772, 3.775, 1.7725),
    (-6.594, 1.336, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 2.339973, None),  # 12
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
