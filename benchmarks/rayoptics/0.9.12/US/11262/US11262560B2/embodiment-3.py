"""Infrared lens with four plastic lenses, 4 elements, 2.11 mm, f/1.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.2116, -0.051799, -0.10484, 0.40769, -0.59697, 0.29788, -0.14188, 0.075628),
    4: (-0.84759, -0.21665, -0.066371, 0.32704, -0.63087, 0.39685, -0.12803, 0.08037),
    5: (-0.19058, -0.14131, 0.00060706, 0.21486, -0.88372, 1.2274, -0.65417, 0.12615),
    6: (-0.18903, -0.045148, 0.31591, -1.2755, 1.923, -1.757, 0.93842, -0.19343),
    7: (-153.47, -0.01961, 1.2094, -6.2331, 15.125, -20.617, 14.775, -4.5115),
    8: (-0.34918, 0.62799, -1.5253, 2.7489, -2.7045, 1.3344, -0.36734, 0.18542),
    9: (-2.3306, -0.35894, -0.11429, 0.17494, 0.22891, -0.57268, 0.38333, -0.079528),
    10: (-4.6583, -0.073907, -0.38187, 0.74324, -0.78769, 0.45476, -0.13121, 0.012585),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.237, None),  # 1
    (0.0, -0.237, None),
    (1.126, 0.334, 1.6164),
    (1.086, 0.193, None),
    (1.359, 0.551, 1.6164),  # 5
    (3.415, 0.346, None),
    (-2.895, 0.287, 1.6164),
    (-1.26, 0.035, None),
    (1.135, 0.287, 1.6164),
    (0.877, 0.494, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.3, None),  # 12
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
