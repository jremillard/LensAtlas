"""Infrared lens, 4 elements, 1.235 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-18.043, 0.66669, -0.62719, -0.50887, 0.91321, -0.66663, -0.92318),
    3: (-56.553, 1.7321, -4.1744, 18.928, -71.236, 85.793, -13.735),
    5: (20.226, 1.0525, -6.4427, 19.822, -105.35, 462.7, -1164.7),
    6: (-1.4223, 0.10442, -2.474, 9.8575, -1.7606, -96.635, 143.83),
    7: (-0.54258, 1.9915, -1.3391, -24.476, 235.34, -710.22, 791.08),
    8: (-1.937, -1.2388, 9.2976, -48.885, 144.1, -215.73, 132.98),
    9: (-6.4064, -0.45053, 6.7284, -40.043, 112.77, -164.05, 94.888),
    10: (-4.8447, -1.3636, 9.3323, -38.227, 86.191, -104.87, 53.155),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, None),  # 1
    (-2.034, 0.267, 1.5264),
    (-2.15, 0.16, None),
    (0.0, -0.051, None),
    (2.329, 0.564, 1.5264),  # 5
    (-1.18, 0.281, None),
    (-0.441, 0.34, 1.6149),
    (-0.515, 0.031, None),
    (0.671, 0.278, 1.5264),
    (0.693, 0.539, None),  # 10
    (0.0, 0.3, 1.51),
    (0.0, 0.045, None),  # 12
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
