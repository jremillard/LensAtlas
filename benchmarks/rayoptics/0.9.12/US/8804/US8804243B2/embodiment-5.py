"""Zoom lens, 16 elements, 1 to 8.68 mm, f/1.86 to 3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d15, d21, d23, d31
    1: (0.169, 4.29, 1.388, 0.411, 0.190843),
    2: (2.56, 1.899, 0.713, 1.086, 0.192915),
    3: (4.123, 0.336, 0.558, 1.242, 0.193558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000512421, 1.27782e-05, -2.63271e-06, 2.20605e-07),
    11: (0.0, 0.0327428, -0.0106953, 0.00153569, 0.0),
    12: (0.0, 0.0295087, 0.00662079, 0.00773681, -0.00412861),
    15: (0.0, 0.001055, -0.0051996, 0.0037117, -0.000161702),
    17: (0.0, -0.00904898, 0.000504725, 0.0, 0.0),
    18: (0.0, -0.00449498, 0.00219784, -0.000315141, 2.56765e-05),
    22: (0.0, -0.0206794, 0.00850045, -0.00743788, 0.00431314),
    23: (0.0, 0.0114149, 0.00285778, -0.00571701, 0.00440243),
    24: (0.0, 0.00938224, 0.0278041, -0.0173924, 0.00583517),
    25: (0.0, -0.0404338, 0.0397019, -0.021234, 0.00732049),
    26: (0.0, -0.0244745, 0.000837892, -0.00157344, -0.000634599),
    27: (0.0, 0.0258151, -0.00262882, -0.00210872, -0.000139325),
    29: (0.0, 0.0507684, -0.00947983, 0.00802871, -0.00349488),
}  # fmt: skip


def rows(d10, d15, d21, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-29.5634, 0.23, 1.91082),  # 1
        (8.2093, 0.024, 1.5342),
        (8.6589, 0.531, None),
        (19.0651, 0.53, 1.618),
        (-31.858, 0.036, None),  # 5
        (45.3376, 0.222, 1.84666),
        (7.3101, 0.933, 1.72916),
        (-14.5162, 0.036, None),
        (6.3803, 0.759, 1.883),
        (-35.0094, d10, None),  # 10
        (-9.6674, 0.169, 1.88202),
        (2.0847, 0.489, None),
        (-2.4591, 0.109, 1.788),
        (2.8608, 0.399, 2.0017),
        (-15.2541, d15, None),  # 15
        (0.0, 0.382, None),
        (3.0513, 0.633, 1.88202),
        (-7.6178, 0.181, None),
        (3.6461, 0.559, 1.48749),
        (-5.4146, 0.109, 2.0006),  # 20
        (2.7157, d21, None),
        (2.3905, 0.669, 1.55332),
        (-3.365, d23, None),
        (-2.8626, 0.169, 1.88202),
        (2.7252, 0.423, None),  # 25
        (2.1268, 1.081, 1.59201),
        (-2.7003, 0.496, None),
        (-20.6245, 0.393, 1.68893),
        (-5.037, 0.603, None),
        (0.0, 0.408, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
