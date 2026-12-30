"""Miniature camera lens, 3 elements, 4.501 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.23811, -0.0889097, 0.0572772, -0.439155, 0.367743),
    3: (-4.42579, -0.230878, 0.211768, -0.336818, 0.181188),
    4: (-2.81268, -0.0524869, 0.11361, -0.27695, 0.211041),
    5: (-27.2034, 0.042788, 0.00938861, -0.00957823, 0.00325755),
    6: (-6.21575, -0.000163149, -0.000348201, -0.000291717, 3.59434e-05),
    7: (14.4403, 0.000755552, -0.00215347, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (2.842, 1.25, 1.583126),
    (-1.083, 0.28, None),
    (-0.764, 1.0, 1.81474),
    (-6.085, 0.33, None),  # 5
    (1.796, 1.5, 1.49171),
    (24.414, 0.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.941846, None),  # 9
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
