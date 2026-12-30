"""Miniature camera lens, 6 elements, 3.4819 mm, f/1.8439. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1167, -0.02772, 0.1871, -0.9852, 2.968, -5.391, 5.671, -3.193, 0.7264, 0.0),
    2: (32.1128, -0.1907, 0.2189, 0.1235, -1.88, 5.518, -8.768, 7.315, -2.516, 0.0),
    3: (26.5986, -0.2928, 0.5555, -0.2752, -0.7514, 2.069, -2.773, 2.344, -0.9292, 0.0),
    4: (8.0536, -0.167, 0.06926, 1.898, -8.152, 16.73, -16.9, 5.076, 2.63, 0.0),
    5: (0.0, -0.09649, -0.1962, -0.4647, 5.231, -22.93, 52.44, -62.73, 31.21, 0.0),
    6: (0.0, -0.0105, 0.1376, -1.74, 5.385, -10.42, 12.45, -8.507, 2.666, 0.0),
    8: (66.8487, -0.1143, 0.1064, -0.2557, 0.4985, -0.3524, 0.04157, 0.04925, -0.01522, 0.0),
    9: (10.0, 0.02886, -0.1037, 0.1782, -0.6861, 1.128, -1.036, 0.5369, -0.1423, 0.01476),
    10: (-17.0955, -0.1152, 0.6697, -1.229, 1.173, -0.6967, 0.2546, -0.05141, 0.004342, 0.0),
    11: (0.5651, -0.1026, 0.0437, -0.001776, 0.0006089, -0.0008778, 0.0002104, -1.541e-05, 0.0, 0.0),
    12: (-11.1245, -0.1137, 0.05195, -0.02151, 0.007967, -0.002096, 0.0002956, -1.625e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3498, 0.6248, 1.54),  # 1
    (5.7551, 0.0783, None),
    (5.6379, 0.2037, 1.66),
    (2.7124, 0.2563, None),
    (31.0736, 0.3219, 1.54),  # 5
    (-6.0826, 0.109, None),
    (-4.1489, 0.2299, 1.66),
    (-11.5835, 0.3089, None),
    (6.8446, 0.5619, 1.54),
    (-1.4302, 0.1874, None),  # 10
    (-3.4868, 0.3507, 1.53),
    (1.2909, 0.2, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5071, None),  # 14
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
