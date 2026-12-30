"""Miniature camera lens, 5 elements, 5.135 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    2: (-21.365693, 0.46608762, 6.226417, -50.423972, 181.37743, -350.04843, 283.50045, 193.07054, -631.69709, 462.65769, 16.287253, -172.36525, 61.029992),
    3: (8.424346, -0.38974648, 4.4559307, -24.151496, 72.871768, -111.95508, 12.462216, 272.29728, -484.35836, 348.77314, -50.089208, -68.013251, 27.966323),
    4: (-17.620841, -0.05293198, 0.62703036, 10.545577, -114.45553, 503.92311, -1194.9911, 1474.4707, -404.54823, -1422.1313, 2103.849, -1237.6242, 280.52258),
    5: (-0.07392861, 0.72695152, -6.9511296, 42.467376, -163.71076, 427.68735, -748.59151, 770.7798, -168.31315, -705.20258, 1007.1072, -590.28661, 134.53911),
    6: (-25.76074, -0.13047327, 2.4330135, -17.22629, 58.61431, -117.73102, 134.32269, -39.494616, -128.81457, 222.13602, -169.88467, 66.524528, -10.820674),
    7: (-7.7752965, 0.18648074, -0.43671603, -2.035402, 13.278377, -36.51198, 52.998878, -30.64348, -21.830861, 52.017462, -39.148179, 14.133341, -2.0643976),
    8: (-0.34411762, 1.7506684, -8.8378884, 26.904187, -52.233138, 61.068047, -37.054091, 1.5832337, 14.039265, -9.3393438, 2.1834569, 0.057083905, -0.073356919),
    9: (-1.20717889, 2.3613459, -7.9481912, 13.125291, -11.158499, 2.0825154, 3.460501, -0.007748113, -4.971904, 5.018595, -2.3388096, 0.5523098, -0.053575879),
    10: (3.7225205, 1.3643615, -2.6424994, -6.4556732, 30.542833, -51.745586, 48.761547, -27.217236, 8.2753322, -0.65126134, -0.40676099, 0.13421928, -0.013122928),
    11: (-5.0651215, 0.27621535, -0.83109265, -0.93114867, 5.2125282, -7.7790765, 5.9569451, -2.2931301, 0.097168883, 0.31712682, -0.14398589, 0.027639801, -0.0020727099),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.50314, 0.535, 1.53049),
    (628.41695, 0.115, None),
    (-4.44531, 0.37, 1.62272),
    (-62.81988, 0.637, None),  # 5
    (-4.17719, 0.469, 1.58023),
    (-6.40179, 0.594, None),
    (-104.73546, 0.424, 1.634),
    (-6.00379, 0.4, None),
    (-15.1222, 0.684, 1.53001),  # 10
    (2.46325, 0.49, None),
    (0.0, 0.21, 1.51633),
    (0.0, 0.394, None),  # 13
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
