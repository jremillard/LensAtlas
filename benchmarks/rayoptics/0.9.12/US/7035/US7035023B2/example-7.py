"""Miniature camera lens, 3 elements, 4.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11.5337, -0.0857102, 0.0408806, -0.404333, 0.380692),
    3: (-4.47773, -0.28143, 0.2437, -0.219842, 0.0715971),
    4: (-1.94984, -0.0792771, 0.190049, -0.190377, 0.0824546),
    5: (-3.3598, 0.0224381, 0.0306595, -0.0134054, 0.00219811),
    6: (-5.72559, 0.00529837, -0.000320106, 5.79967e-05, -2.83865e-06),
    7: (-23.5691, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (3.845, 1.3, 1.49171),
    (-1.187, 0.45, None),
    (-0.668, 1.0, 1.58306),
    (-2.931, 0.27, None),  # 5
    (1.695, 1.45, 1.49171),
    (5.54, 0.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.021073, None),  # 9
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
