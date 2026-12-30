"""Miniature camera lens, 4 elements, 4.67 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.6027, -0.022016, 0.012881, -0.01724, 0.0, 0.0),
    2: (50.0, -0.0063364, 0.015278, 0.0, 0.0, 0.0),
    3: (50.0, -0.070297, 0.023018, -0.0016548, 0.0, 0.0),
    4: (-17.846, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (37.227, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.7663, -0.054118, 0.015337, -0.0034802, 0.00052167, 2.3861e-06),
    7: (-1.7611, -0.083633, 0.016505, -0.0017409, 8.9416e-05, -1.227e-06),
    8: (-3.6722, -0.046783, 0.088083, -0.001135, 7.934e-05, -2.4483e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.4, 0.95, 1.58913),  # 1
    (-48.443, 0.65, None),
    (-16.476, 0.6, 1.583),
    (2.973, 0.31, None),
    (13.849, 1.75, 1.5318),  # 5
    (-1.34, 0.1, None),
    (2.491, 0.75, 1.583),
    (1.012, 1.0, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.616311, None),  # 10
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
