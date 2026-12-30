"""Miniature camera lens, 6 elements, 3.09 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-56.0011, 0.0546385, -0.390708, 0.275977, -0.321164, -0.233837, -0.0868706),
    3: (-7.96121, -0.140357, -0.203447, 0.0166079, 0.190775, -0.26041, -0.0689493),
    4: (-10.8533, -0.0575325, -0.195696, 0.354905, -0.662505, 1.10309, -0.640337),
    5: (-12.7363, -0.0389238, -0.0677109, 0.150826, -0.353117, 0.361668, -0.121687),
    6: (-20.0, -0.145157, -0.0387234, 0.258615, -0.308858, 0.124996, 0.0),
    7: (-20.0, -0.0715297, -0.111829, 0.101154, -0.0848646, 0.0322418, 0.0),
    8: (-4.15719, 0.0704374, 0.0151446, -0.237499, 0.285284, -0.174611, 0.0468735),
    9: (-1.0302, 0.0778134, 0.0114674, 0.0121265, 0.00777611, -0.00146258, 0.0),
    10: (-0.826626, 0.046687, 0.0294266, 0.000903157, -0.0013222, -6.22409e-05, 0.0),
    11: (-7.85259, -0.0115143, 0.108604, -0.123704, 0.065306, -0.0174295, 0.0023053),
    12: (-1.0, -0.131216, 0.0113732, 0.00873584, -0.00879566, -0.000567582, 0.00110697),
    13: (-4.38545, -0.0975667, 0.039909, -0.0139891, 0.00237177, -0.000206385, 1.27977e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.008, None),  # 1
    (3.5615, 0.528, 1.535),
    (-1.78074, 0.145, None),
    (-9.7551, 0.265, 1.614),
    (1.98759, 0.271, None),  # 5
    (4.6725, 0.451, 1.543),
    (-50.0, 0.184, None),
    (-2.67188, 0.464, 1.535),
    (-1.02621, 0.12, None),
    (-1.66667, 0.315, 1.535),  # 10
    (-0.98493, 0.1, None),
    (3.4654, 0.356, 1.53),
    (0.65396, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.291, None),  # 15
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
