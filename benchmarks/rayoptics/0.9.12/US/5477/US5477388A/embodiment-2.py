"""Wide-angle lens, 12 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1141.843, 9.868, 1.77279),  # 1
    (94.601, 85.526, None),
    (590.915, 85.449, 1.61293),
    (-210.851, 71.236, 1.713),
    (-495.018, 1.315, None),  # 5
    (139.541, 9.868, 1.6516),
    (97.296, 23.026, None),
    (176.25, 39.473, 1.62004),
    (-201.482, 84.21, 1.80411),
    (208.521, 1.315, None),  # 10
    (131.381, 13.157, 1.58144),
    (-540.218, 24.342, None),
    (211.677, 19.736, 1.5168),
    (-96.54, 6.578, 1.79631),
    (242.213, 7.894, None),  # 15
    (-3841.914, 4.605, 1.79504),
    (159.372, 34.21, 1.5168),
    (-110.558, 1.315, None),
    (1646.11, 23.026, 1.5168),
    (-172.89, 250.995, None),  # 20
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
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
