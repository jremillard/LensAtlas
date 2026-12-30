"""Miniature camera lens, 6 elements, 2.66 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-65.26, -0.00023859, -0.060213, 1.1646, -10.775, 61.87, -217.36, 463.89, -548.45, 276.54),
    2: (-93.244, -0.053551, -0.23247, 8.0865, -105.7, 851.04, -4207.3, 12584.0, -20840.0, 14773.0),
    3: (-96.301, -0.24602, -0.30345, 2.9467, -25.55, 114.86, -186.03, -369.71, 1851.0, -1888.0),
    4: (-0.11059, 0.26864, -3.2911, 19.44, -93.296, 331.1, -823.53, 1343.0, -1287.6, 554.43),
    5: (-98.899, 0.11407, -1.778, 9.2124, -35.914, 99.844, -188.33, 225.8, -154.12, 45.385),
    6: (-41.371, 0.21081, -0.88524, 2.5485, -6.6384, 13.443, -19.25, 17.917, -9.5266, 2.1536),
    7: (-35.518, -0.32358, 0.50307, -1.1939, 2.5642, -4.8672, 6.4162, -4.2414, 0.91219, 0.10125),
    8: (-6.853, -0.14655, -0.42137, 2.4131, -7.1653, 13.048, -15.273, 11.041, -4.447, 0.76235),
    9: (-9.8882, 0.26277, -2.1481, 7.0233, -15.007, 21.942, -21.237, 12.845, -4.3697, 0.63554),
    10: (-2.995, -0.32829, 0.11243, 0.18755, -0.063824, -0.82174, 1.6341, -1.2952, 0.47178, -0.065614),
    11: (-0.86651, -0.48824, 0.39234, -0.24857, 0.11212, -0.036201, 0.00826, -0.0012729, 0.00011861, -5.0056e-06),
    12: (-2.3258, -0.24675, 0.21311, -0.12334, 0.047595, -0.012313, 0.0021045, -0.00022763, 1.41e-05, -3.8068e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.468, 0.21, 1.6701),  # 1
    (6.964, 0.109, None),
    (19.441, 0.444, 1.5661),
    (-1.293, 0.03, None),
    (-19.862, 0.2, 1.6701),  # 5
    (2.107, 0.197, None),
    (6.319, 0.397, 1.5444),
    (6.256, 0.412, None),
    (-1.469, 0.521, 1.5346),
    (-1.048, 0.03, None),  # 10
    (1.037, 0.585, 1.6701),
    (0.801, 0.52, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.648, None),  # 14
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
