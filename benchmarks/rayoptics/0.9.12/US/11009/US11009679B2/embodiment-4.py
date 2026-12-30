"""Infrared projection lens, 3 elements, 4.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.28762, 0.013589, 0.12126, -0.73627, 2.8705, -5.9017, 6.3347, -2.7556),
    4: (-146.22, 0.16193, -0.19416, 0.23439, 0.35854, -2.6531, 4.3969, -2.784),
    5: (-28.281, -2.7394, 38.785, -674.99, 8299.3, -64278.0, 272380.0, -475000.0),
    6: (2.7667, 1.1642, -4.2362, -267.73, 8732.3, -137100.0, 1015500.0, -2930000.0),
    7: (-170.85, -1.5475, 14.958, -144.28, 897.14, -3425.9, 7188.6, -6151.7),
    8: (-1.6623, -0.55562, 2.1309, -12.893, 38.135, -60.214, 39.8, -2.0552),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.479, None),  # 1
    (0.0, -0.479, None),
    (0.921, 0.74, 1.6125),
    (6.376, 0.61, None),
    (-0.99, 0.25, 1.6125),  # 5
    (0.73, 0.606, None),
    (-2.318, 0.754, 1.6125),
    (-0.792, 0.544, None),  # 8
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
