"""Wide-angle lens, 5 elements, 1.872 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-46.344, 0.23564, -0.0087496, -0.37052, 0.93162, -1.0801, 0.63981, -0.15388, 0.0, 0.0),
    2: (-16.361, 0.98963, 6.4026, -96.575, 733.04, -2987.7, 6371.3, -5445.5, 0.0, 0.0),
    3: (-11.122, 0.15454, 0.25776, -1.2295, 2.02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (8.6441, -1.464, 6.4427, -43.736, 190.4, -503.06, 819.44, -768.86, 319.91, 0.0),
    5: (-15.0, -1.2878, 4.8496, -22.767, 7.7526, 314.1, -1250.8, 2288.8, -2138.4, 822.18),
    6: (-10.0, -0.33012, 4.8256, -28.001, 79.265, -130.6, 133.75, -84.027, 29.288, -4.2233),
    7: (8.0511, 0.00086382, 3.33, -16.582, 41.437, -63.71, 63.357, -39.945, 14.552, -2.336),
    8: (-0.71893, 0.33148, -0.014604, -1.3449, 3.9433, -5.3404, 3.8384, -1.4299, 0.23669, -0.0090705),
    9: (-36.795, -0.2347, 0.16167, -1.4488, 3.9823, -5.4041, 4.0001, -1.6364, 0.34804, -0.030096),
    10: (-4.0204, -0.2594, 0.21508, -0.13868, 0.070052, -0.029375, 0.0093811, -0.001987, 0.00023966, -1.2262e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.628, 0.529, 1.5661),  # 1
    (1.517, 0.299, None),
    (2.645, 0.81, 1.5444),
    (-5.184, 0.06, None),
    (3.054, 0.23, 1.6153),  # 5
    (-67.851, 0.06, None),
    (-6.203, 1.077, 1.5444),
    (-0.784, 0.03, None),
    (2.204, 0.495, 1.67),
    (0.684, 0.5, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.42, None),  # 12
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
