"""Infrared lens, 4 elements, 1.24 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.9647, 0.39072, -0.11987, 0.96614, -4.7391, 7.0416, -3.2699),
    3: (-12.054, 0.74385, 0.2786, -3.6634, 23.758, -80.173, 92.492),
    5: (20.599, 0.35054, -5.3357, 46.172, -323.81, 1086.9, -1562.9),
    6: (-1.793, -0.1268, -0.55462, -9.6077, 66.698, -187.47, 190.73),
    7: (-0.54846, 2.4425, -14.141, 74.097, -172.01, 180.64, -31.841),
    8: (-2.0148, -0.46566, -0.88766, 9.5108, -16.301, 9.3283, -0.8906),
    9: (-6.6486, 0.37894, -4.0054, 21.171, -66.049, 106.16, -73.791),
    10: (-4.9356, -0.47215, -0.14922, 4.0462, -13.684, 16.101, -6.7724),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, None),  # 1
    (-1.168, 0.264, 1.5264),
    (-1.312, 0.352, None),
    (0.0, -0.029, None),
    (2.446, 0.584, 1.5264),  # 5
    (-1.277, 0.258, None),
    (-0.465, 0.308, 1.6149),
    (-0.579, 0.035, None),
    (0.705, 0.4, 1.5264),
    (0.831, 0.507, None),  # 10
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
