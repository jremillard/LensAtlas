"""Miniature camera lens, 3 elements, 4.298 mm, f/4.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.624549, -0.0320099, -0.0877267, 0.438838, -0.772154, 0.0),
    2: (-4.29483, -0.039659, -0.0349514, 0.0322673, -0.0138774, 0.0),
    3: (-7.39263, -0.054543, 0.0671626, -0.0589742, 0.0316951, -0.00638272),
    4: (-1.564923, 0.0291194, 0.0099504, -0.00316406, 0.000604822, -1.51858e-05),
    5: (-5.25824, -0.00217915, -0.0011808, 0.000155145, 5.72196e-05, -1.12386e-05),
    6: (-5.2139, -0.0239973, 0.00544891, -0.00151952, 0.000257636, -1.81089e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.859, 1.2, 1.58313),  # 1
    (-2.876, 1.0, None),
    (-1.211, 0.8, 1.607),
    (-3.191, 0.1, None),
    (1.309, 1.12, 1.525),  # 5
    (1.947, 0.64, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.45, 1.51633),
    (0.0, 0.494039, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
