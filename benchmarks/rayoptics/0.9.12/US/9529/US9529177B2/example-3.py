"""Miniature camera lens, 5 elements, 3.91 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (0.6736945, 0.055691212, -1.1813677, 3.3705757, 3.0724403, -44.108786, 118.12256, -154.52356, 102.61556, -27.771488),
    3: (-9.8317369, -0.14398494, 0.17153404, -2.66591, 13.128732, -34.905368, 54.446649, -50.083178, 25.355073, -5.5176755),
    4: (11.359579, -0.097403609, 1.5532103, -2.6890554, -5.7488144, 34.214938, -68.854274, 73.186655, -40.588481, 9.2224808),
    5: (-11.000009, 0.15700072, 0.47557808, -1.9544068, 5.6811847, -13.397146, 22.264432, -23.593007, 14.281209, -3.7142077),
    6: (-1.63443532, -0.28737317, 2.0287091, -8.1749895, 25.128564, -52.527822, 72.129471, -61.502473, 29.263832, -5.9139974),
    7: (-4.5284237, -1.1025262, 2.3730234, -2.1434266, 1.5289185, -4.5347954, 11.008287, -12.491082, 6.729343, -1.4161463),
    8: (5.8254167, -0.027430453, 2.4867637, -11.841763, 27.538798, -38.337606, 33.330205, -17.684486, 5.2121189, -0.65097887),
    9: (9.000009, -0.27271024, 0.36141825, -0.24925077, 0.27182167, -0.35920902, 0.27290731, -0.09566108, 0.0034256749, 0.0042748545),
    10: (-2.6986329, 0.091815632, -0.2392312, 0.65680642, -1.2831843, 1.5054535, -1.0775925, 0.46633239, -0.11223978, 0.011519649),
    11: (1.1059426, 0.0038702606, -0.017551223, 0.054919685, -0.25264825, 0.37772497, -0.27884123, 0.11257599, -0.023849745, 0.0020724113),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (2.1485, 0.6718, 1.54488),
    (-2.9464, 0.1038, None),
    (-3.8644, 0.25, 1.63351),
    (67.0461, 0.6481, None),  # 5
    (-0.9819, 0.3828, 1.54488),
    (-0.7297, 0.1098, None),
    (-5.7341, 0.55, 1.63351),
    (-22.117, 0.3071, None),
    (-3.2067, 0.5129, 1.54488),  # 10
    (4.5673, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.4666, None),  # 13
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
