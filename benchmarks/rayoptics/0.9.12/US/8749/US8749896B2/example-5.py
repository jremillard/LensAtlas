"""Miniature camera lens, 6 elements, 4.408 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.2031467, -0.01493162, 0.09743013, -0.3140384, 0.5905527, -0.6024478, 0.2486372, 0.06387669, -0.06936916),
    3: (4.195552, 0.01179916, -0.1115877, 0.1487635, -0.2246619, 0.2261243, -0.2284736, 0.1638492, -0.07378581),
    4: (-6.184749, 0.01167215, -0.3239706, 0.8547288, -2.035745, 2.760819, -1.979039, 0.5789816, -0.01896735),
    5: (-42.63083, 0.05312612, -0.1937827, 0.8677641, -2.138116, 2.700828, -1.744236, 0.4950198, -0.03234074),
    6: (-0.2761375, -0.008731002, -0.06331866, -0.04228501, 0.2070388, -0.218784, 0.1178926, -0.02715538, 0.001000263),
    7: (48.98416, -0.1028213, 0.6288485, -2.200557, 4.294787, -5.1186, 3.690096, -1.51767, 0.2898127),
    8: (0.424318, 0.05833692, 0.04663334, 0.1321162, -0.3765964, 0.3861653, -0.1961896, 0.03510284, 0.001071886),
    9: (-9.525822, 0.08896688, -0.1622853, -0.05751647, 0.365832, -0.429177, 0.2781225, -0.09782456, 0.01368632),
    10: (1.558786, 0.1003804, -0.1439497, -0.02205203, 0.0362407, -0.005537853, -0.004325643, 0.001280814, 0.0002196046),
    11: (-25.74112, 0.01777277, -0.03796602, -0.02399995, 0.004183594, 0.003493481, -0.000424256, -4.296418e-05, 3.837868e-05),
    12: (-3.843733, -0.01107276, -0.4929364, 0.3236916, -0.0117519, -0.05296947, 0.02454097, -0.005557692, 0.0005546509),
    13: (-7.087386, -0.005771609, -0.205733, 0.1537157, -0.03770407, -0.001230394, 0.003084195, -0.001027911, 0.0001355488),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.169, None),  # 1
    (1.8526, 0.728, 1.53391),
    (5.379, 0.216, None),
    (7.9008, 0.35, 1.63351),
    (2.7098, 0.1, None),  # 5
    (3.8294, 0.429, 1.53391),
    (-49.0566, 0.52, None),
    (-2.6023, 0.4, 1.53391),
    (-1.2476, 0.1, None),
    (4.5059, 0.4, 1.63351),  # 10
    (1.8318, 0.491, None),
    (3.2337, 0.524, 1.53391),
    (1.539, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.178, None),  # 15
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
