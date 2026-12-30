"""Wide projection zoom with an intermediate image, 7.22 to 7.72 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.36  # no value depends on it
DISTANCE = 1100.0  # of the object

POSITIONS = {  # d30, d32, d34, d40, d45, d61
    1: (5.0844, 11.7317, 74.6222, 2.0995, 17.1124, 0.0147),
    2: (4.4044, 12.0947, 71.8659, 6.5681, 15.7171, 0.02136),
    3: (3.5601, 12.5117, 68.8635, 11.2409, 14.4742, 0.03046),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 3.47339e-05, -6.74283e-07, -3.45951e-08, 1.51025e-09, -1.70058e-11, -4.88886e-14, 2.3279e-15, -1.29625e-17),
    2: (-0.81422, 7.29749e-05, -4.65798e-06, 9.07093e-09, 1.38885e-10, 6.41794e-13, 4.24196e-15, 3.10765e-16, -7.64882e-18),
    11: (0.0, 0.0, -1.89513e-05, 0.0, -3.99376e-08, 0.0, -9.35343e-11, 0.0, -1.63883e-12),
    12: (0.0, 0.0, 3.93978e-06, 0.0, 4.49592e-09, 0.0, 1.9327e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d32, d34, d40, d45, d61):
    """Surfaces 1 to 61: radius (0 is flat), thickness, index."""
    return [
        (108.5749, 9.8609, 1.5094),  # 1
        (34.6939, 20.3069, None),
        (70.3956, 3.5, 1.72916),
        (38.3103, 11.498, None),
        (77.828, 2.55, 1.8348),  # 5
        (27.7127, 17.4522, None),
        (-96.0889, 14.2662, 1.8042),
        (599.9549, 1.5049, None),
        (177.6099, 4.954, 1.8042),
        (-97.5624, 16.4529, None),  # 10
        (-26.0672, 10.0, 1.51623),
        (-19.7771, 0.5, None),
        (-173.2601, 8.2416, 1.497),
        (-25.513, 1.5457, None),
        (-29.6021, 2.5, 1.86966),  # 15
        (293.5742, 0.5281, None),
        (279.3962, 12.5, 1.497),
        (-34.3421, 0.2, None),
        (198.855, 4.7303, 1.497),
        (-349.393, 53.3302, None),  # 20
        (179.397, 11.0, 1.92286),
        (-211.7333, 0.2, None),
        (46.447, 8.1266, 1.92286),
        (60.4899, 0.2, None),
        (41.568, 7.7327, 1.92286),  # 25
        (53.1262, 8.0559, None),
        (207.2396, 2.65, 1.8042),
        (49.4271, 30.5528, None),
        (-41.3601, 11.0, 1.92286),
        (-44.0, d30, None),  # 30
        (-71.9917, 11.0, 1.738),
        (101.1659, d32, None),
        (-147.8439, 9.3268, 1.86966),
        (-50.319, d34, None),
        (404.6854, 15.0, 1.59282),  # 35
        (-67.507, 6.02, None),
        (-69.5326, 2.0, 1.5927),
        (-346.153, 0.2, None),
        (163.6211, 5.056, 1.497),
        (-163.6211, d40, None),  # 40
        (41.3442, 5.1641, 1.5927),
        (88.8171, 4.3365, None),
        (0.0, 8.0093, None),
        (63.11, 1.5, 1.51633),
        (28.8991, d45, None),  # 45
        (-47.0053, 1.5, 1.738),
        (73.8399, 3.0104, None),
        (262.7112, 5.848, 1.437),
        (-48.2477, 1.0, None),
        (67.9222, 8.3, 1.497),  # 50
        (-98.5282, 9.5016, None),
        (55.6323, 2.5, 1.673),
        (39.873, 3.1875, None),
        (46.1792, 18.6104, 1.437),
        (-63.1006, 7.9648, None),  # 55
        (0.0, 39.329, 1.5168),
        (0.0, 4.5952, None),
        (0.0, 0.55, 1.5168),
        (0.0, 4.0, None),
        (0.0, 1.9, 1.5168),  # 60
        (0.0, d61, None),  # 61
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
