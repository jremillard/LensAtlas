"""Reproduction lens for a close object, 15 elements, 44.61 mm, magnification 0.32, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 49.9348  # of the object

ASPHERES = {  # surface: K, A4, A6
    7: (-1.0, 6.26501e-05, -5.3585e-08),
    8: (-2.84, 7.35168e-05, 0.0),
    15: (0.0, -2.09235e-05, 0.0),
    16: (-86.4, 2.94789e-05, 0.0),
    22: (0.0, 4.47741e-05, 0.0),
    23: (0.0, 7.95877e-05, 0.0),
    26: (0.0, -0.000125123, 0.0),
    27: (0.0, -1.31313e-05, 0.0),
    28: (0.0, 2.51968e-05, 0.0),
    29: (0.0, -0.000266681, -4.98113e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1300.0, 7.1, 1.744),  # 1
    (-105.419, 0.3, None),
    (140.388, 7.39, 1.744),
    (-194.275, 30.91, None),
    (30.039, 4.14, 1.65844),  # 5
    (28.128, 4.56, None),
    (-15.258, 1.5, 1.68893),
    (18.328, 3.61, None),
    (31.151, 5.16, 1.497),
    (-21.226, 1.47, None),  # 10
    (-145.25, 4.18, 1.84666),
    (-16.098, 1.5, 1.72047),
    (80.466, 0.92, None),
    (0.0, -0.82, None),
    (18.401, 4.16, 1.53366),  # 15
    (-87.438, 0.3, None),
    (-154.898, 1.5, 1.72047),
    (16.958, 5.83, 1.618),
    (-27.784, 0.1, None),
    (0.0, 21.0, 1.84666),  # 20
    (0.0, 0.1, None),
    (23.425, 4.91, 1.497),
    (-57.533, 0.31, None),
    (17.089, 2.69, 1.70154),
    (9.61, 5.1, None),  # 25
    (114.912, 4.56, 1.53366),
    (-15.0, 0.61, None),
    (-14.365, 1.5, 1.53366),
    (30.245, 3.0, None),
    (0.0, 0.3, 1.51633),  # 30
    (0.0, 0.7, None),  # 31
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
radius, thickness, index = ROWS[27]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[28][0], 0.0, None)], first=28))
print(json.dumps(out))
