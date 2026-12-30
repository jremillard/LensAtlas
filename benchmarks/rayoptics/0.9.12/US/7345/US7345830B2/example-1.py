"""Camera lens, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.2767, -0.04976, 1.023, -10.37, 10.18, 122.0, 197.0, -1500.0, -17000.0),
    3: (0.0, -0.1716, -1.29, -12.59, -30.78, 235.6, 110.2, -17660.0, 24990.0),
    4: (0.64, -1.312, 0.009231, 39.28, -145.5, -868.4, 2401.0, 36110.0, -175000.0),
    5: (-3.632, -2.346, -18.44, 109.0, 28.04, -686.1, -855.2, 5757.0, 2847.0),
    6: (-1.2533, -2.029, 6.589, 2.914, -28.31, -202.4, 209.0, 2525.0, -5427.0),
    7: (-0.4072, -0.3573, -6.054, -0.1781, 20.27, -56.87, 40.09, 178.4, -473.4),
    8: (-7.293, 1.211, -5.793, -15.8, 5.763, 49.83, 18.94, -36.9, -17.82),
    9: (-4.869, 0.4703, -7.319, 10.38, -17.46, -13.39, 70.94, 98.25, -229.3),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.3559, 0.20958, 1.46825),
    (6.2432, 0.1654, None),
    (-0.3413, 0.13055, 1.602929),
    (-0.8857, 0.01741, None),  # 5
    (0.5895, 0.15644, 1.508692),
    (0.6129, 0.04784, None),
    (0.2826, 0.1485, 1.508692),
    (0.304, 0.12184, None),
    (0.0, 0.06962, 1.51633),  # 10
    (0.0, 0.12094, None),  # 11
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
