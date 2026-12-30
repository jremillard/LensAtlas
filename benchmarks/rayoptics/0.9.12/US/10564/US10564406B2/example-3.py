"""Endoscope objective, 6 elements, 0.674 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.143, -0.0662, 0.051),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.4949, 0.25, 1.8061),  # 1
    (0.6385, 0.4397, None),
    (1.9757, 0.7184, 2.0033),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),  # 5
    (0.0, 0.03, None),
    (0.0, 0.045, None),
    (-1.1755, 0.5685, 2.0033),
    (-1.2113, 0.04, None),
    (3.2658, 0.6, 1.51633),  # 10
    (-2.033, 0.04, None),
    (2.6789, 0.65, 1.72916),
    (-0.809, 0.3, 1.92286),
    (-2.5448, 0.208, None),
    (0.0, 0.4, 1.51633),  # 15
    (0.0, 0.5, 1.5051),  # 16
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
