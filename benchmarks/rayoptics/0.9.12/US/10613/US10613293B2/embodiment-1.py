"""Miniature camera lens, 6 elements, 4.042 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.27062, 0.0037723, 0.0075808, -0.016652, 0.015758, 0.00064716, -0.0091148, 0.0091702),
    2: (-140.0, -0.018567, 0.0065283, 0.019131, 0.010169, -0.00099431, -0.0081469, 0.0093784),
    3: (-19.222, -0.038105, -0.0089198, 0.022719, 0.02175, 0.0016145, -0.0089791, -0.0028964),
    4: (-0.69016, -0.053107, -0.035921, -0.0011986, 0.011125, -0.0070571, -0.0055521, 0.0099175),
    5: (13.812, 0.0042291, -0.0037477, -0.0061809, -0.0011298, -0.0058939, 0.0036285, 0.016346),
    6: (111.31, -0.045291, 0.053247, 0.012871, -0.016622, 0.006189, -0.003332, 0.0028133),
    7: (-46.339, -0.10856, 0.046033, 0.0028021, -0.0011802, -0.00033309, -0.00055773, -0.00021592),
    8: (107.57, -0.072429, 0.0010693, -0.0052525, 0.0047161, 3.5295e-05, -0.00016649, 0.00020649),
    9: (-107.46, -0.038507, 0.01235, -0.0031991, -5.9279e-05, 4.8764e-05, 2.6196e-05, -4.1017e-06),
    10: (-0.63568, 0.029756, 0.0057298, -0.00060164, 0.00024199, -3.5921e-05, -6.2482e-06, 1.1037e-06),
    11: (-3.6431, -0.02497, 0.0055014, 0.0001643, -6.303e-05, -6.1439e-06, 1.5318e-06, -7.4867e-08),
    12: (0.87981, -0.038367, 0.0041231, -0.00027175, 2.0036e-05, -6.359e-06, 8.1364e-07, -3.3139e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.998, 0.423, 1.5449),  # 1
    (6.572, 0.038, None),
    (3.145, 0.22, 1.6397),
    (2.841, 0.321, None),
    (-4.331, 0.21, 1.9229),  # 5
    (-13.223, 0.099, None),
    (4.995, 0.494, 1.5352),
    (-17.238, 0.74, None),
    (10.23, 0.752, 1.5352),
    (-1.664, 0.668, None),  # 10
    (-1.924, 0.321, 1.7292),
    (4.762, 0.192, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 14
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
