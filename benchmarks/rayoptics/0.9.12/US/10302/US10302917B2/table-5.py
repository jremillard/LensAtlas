"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.25124, -0.52511, 0.18448, 0.04787, -0.02709, 0.0),
    2: (-0.1545, 0.43521, 0.48091, -7.16396, 22.16145, -40.56551, 26.46525),
    3: (30.90326, 0.05741, 0.10987, -0.38028, 0.84589, -2.90389, 2.25426),
    4: (0.0, -0.56872, 4.80136, -28.81584, 110.64849, -234.29303, 195.36103),
    6: (-7.64547, -0.56657, 5.52584, -44.06239, 209.46689, -591.95284, 711.9497),
    7: (2.55527, -0.4505, 2.26504, -7.94367, 16.285, -21.78641, 12.9108),
    8: (0.0, -1.17945, 3.22261, -3.73959, -9.73117, 32.84894, -26.27671),
    9: (1.67724, -0.79199, 2.23504, -3.90951, 3.17544, -0.326, -0.77171),
    10: (10.82727, 0.19168, -0.65829, 1.2474, -1.30376, 0.78688, -0.20992),
    11: (-0.82551, 0.47806, -0.51946, 0.37794, -0.14927, 0.0859, -0.03255),
    12: (-10.44873, -0.16635, -0.12514, 0.17437, -0.07213, 0.01339, -0.00096),
    13: (-4.20005, -0.21646, 0.13381, -0.06312, 0.01804, -0.00265, 0.00015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.06469, 0.22756, 1.53175),  # 1
    (0.70606, 0.53807, None),
    (4.30203, 0.52697, 1.53175),
    (-4.41575, 0.04, None),
    (0.0, -0.00994, None),  # 5
    (1.80965, 0.51593, 1.53175),
    (-1.33637, 0.13112, None),
    (15.50065, 0.204, 1.65041),
    (1.65713, 0.41656, None),
    (-3.65019, 0.72385, 1.5441),  # 10
    (-0.72467, 0.03, None),
    (1.03955, 0.3, 1.63916),
    (0.55121, 0.35, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.36088, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
