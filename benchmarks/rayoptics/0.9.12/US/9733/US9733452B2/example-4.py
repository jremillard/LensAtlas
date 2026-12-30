"""Miniature camera lens, 3 elements, 1.301 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (6.5487, -0.52641, -11.052, 10.11, 3387.4, -57513.0, 330020.0),
    4: (0.61435, 0.01964, -16.051, 198.42, -1453.9, 7989.3, -27785.0),
    5: (-1.2102, 1.042, -25.773, 369.52, -1332.8, -1764.0, 19603.0),
    6: (-0.479, 0.33289, 5.5854, 10.169, 16.981, -203.76, 143.79),
    7: (-6.295, 0.13469, -1.2621, 2.7533, -4.7837, 8.0219, -12.976),
    8: (-1.5064, -0.79997, 1.146, -1.1665, 0.51415, -0.62778, 0.74473),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 0.005, None),
    (1.484, 0.545, 1.535),
    (-0.708, 0.202, None),
    (-0.272, 0.255, 1.634),  # 5
    (-0.466, 0.028, None),
    (0.606, 0.25, 1.535),
    (0.8, 0.192, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.13, None),  # 10
    (0.0, 0.4, 1.517),
    (0.0, 0.045, None),  # 12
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
