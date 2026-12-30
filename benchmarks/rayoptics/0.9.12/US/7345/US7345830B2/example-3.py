"""Camera lens, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (2.213, -0.5704, 4.783, -62.39, 67.55, 549.2, 0.03605, -19190.0, 34920.0),
    2: (0.0, -0.235, 2.235, -45.84, 14.55, 1253.0, -814.0, -43650.0, -129800.0),
    4: (0.677, 1.047, -3.782, 55.16, 23.83, -778.5, -1080.0, 26640.0, -50280.0),
    5: (0.021, -0.05821, -18.62, 94.19, -15.08, -620.7, -103.3, 8253.0, -12460.0),
    6: (-6.977, -1.913, 4.037, 2.363, -6.904, -139.3, 19.33, 1637.0, -3258.0),
    7: (-0.3748, -1.61, -7.983, 12.64, 20.97, -109.6, -26.04, 369.0, -445.2),
    8: (-8.366, 2.543, -8.566, -24.27, 2.259, 79.81, 119.8, 47.33, -473.2),
    9: (-5.193, 1.798, -11.46, 10.6, -12.95, -8.499, 72.31, 106.7, -258.6),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.5371, 0.16244, 1.469689),  # 1
    (-1.8316, 0.01722, None),
    (0.0, 0.24136, None),
    (-0.3687, 0.12928, 1.608166),
    (-0.9144, 0.01722, None),  # 5
    (0.424, 0.17937, 1.51081),
    (0.4216, 0.0501, None),
    (0.2767, 0.14684, 1.51081),
    (0.3235, 0.12054, None),
    (0.0, 0.06888, 1.518249),  # 10
    (0.0, 0.12192, None),  # 11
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
