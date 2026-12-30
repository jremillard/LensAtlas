"""Miniature camera lens, 5 elements, 3.73 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36427, -0.1305566, 2.259692, -3.869336, -5.539424, 30.63293, -8.180389, -142.7882, 212.6742, 73.28874, -177.2456, -364.7417, 517.7154, 65.46122, -213.2),
    2: (-59.62706, -0.08111611, 1.118674, -13.89138, 89.81746, -342.7706, 689.5665, -195.0859, -2249.544, 4084.518, 1165.498, -12787.56, 18167.24, -11397.14, 2786.556),
    3: (-96.65288, 0.100504, -1.844082, 3.513826, 5.968492, -26.73368, -3.936681, 232.891, -782.4525, 1493.587, -1751.806, 1040.742, 56.29363, -438.6803, 172.4976),
    4: (5.802951, 0.01099639, -0.6990667, 1.53052, 0.1787896, 4.532803, -25.09005, 29.57493, 47.64064, -171.1629, 166.1509, 22.15661, -169.9367, 127.736, -32.88879),
    5: (-101.0, -0.03018269, 0.6937173, -3.919811, 7.528534, -2.178412, -19.34111, 44.21978, -30.35166, -21.86849, 7.465394, 87.55557, -97.89499, 19.66413, 8.579835),
    6: (-3.121427, 0.01471759, -0.3676316, -0.04915555, -0.9031315, 6.572823, -12.86486, 18.40248, -52.49541, 121.7249, -146.1356, 89.14495, -33.54635, 17.14179, -6.609464),
    7: (-100.5514, -0.1143146, 0.1240267, -6.559954, 31.36872, -87.4038, 152.1149, -131.5753, -78.64053, 355.6473, -368.301, 89.39383, 114.6128, -91.90485, 20.30309),
    8: (-12.15105, -0.523502, -0.04640422, 0.1425161, 0.7800811, -2.566515, 2.412032, -0.1211501, -0.4786535, -0.3041592, 0.02964309, 0.4804832, -0.297623, 0.04156107, 0.00446041),
    9: (-35.42607, -0.08243404, -1.072765, 0.4069279, 1.423043, -0.5826455, -0.9982354, 0.5874552, 0.1693019, -0.06032846, -0.132639, 0.07022032, -0.0006776007, -0.005885038, 0.00098467),
    10: (-4.350813, 0.003844524, -1.052224, 1.146643, 0.9371776, -2.315854, 1.251537, 0.07252635, -0.2689688, 0.0525731, 0.0357745, -0.03880283, 0.02276279, -0.007093172, 0.0008658592),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1753, 0.4477, 1.533914),  # 1
    (22.2518, 0.1, None),
    (-2.3194, 0.3499, 1.633506),
    (-72.0018, 0.101, None),
    (2.1752, 0.3998, 1.533914),  # 5
    (6.1941, 0.6969, None),
    (30.7427, 0.4999, 1.533914),
    (0.9104, 0.0999, None),
    (1.1562, 0.4147, 1.533914),
    (2.7105, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.269333, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
