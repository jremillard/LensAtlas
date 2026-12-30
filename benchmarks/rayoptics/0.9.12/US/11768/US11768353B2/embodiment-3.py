"""Miniature camera lens, 4 elements, 2.73 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.011395, -0.19826, 1.7882, -10.51, 27.793, -0.67821, -183.1, 410.27, -292.67),
    3: (0.0, -0.1837, -1.0475, 12.727, -104.36, 504.38, -1491.0, 2664.4, 2644.9, 1120.6),
    4: (-45.7953, -0.40849, 0.24827, -4.8419, 35.596, -158.08, 441.3, -715.83, 611.12, -208.86),
    5: (99.0, -0.034677, -0.36575, 2.8887, -14.515, 51.162, -118.01, 171.19, -141.93, 51.185),
    6: (2.6803, 0.13854, -0.26649, -0.32472, 5.3612, -20.632, 45.512, -64.01, 53.515, -20.591),
    7: (-0.9006, 0.59691, -1.677, 4.7045, -9.8938, 14.589, -14.157, 8.7362, -3.1688, 0.51911),
    8: (-24.0026, -0.35578, 0.44568, -0.46048, 0.40108, -0.24223, 0.093706, -0.022189, 0.0029373, -0.00016687),
    9: (-4.9005, -0.21483, 0.22934, -0.20125, 0.12782, -0.056624, 0.016898, -0.0032124, 0.00034923, -1.646e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1443, None),  # 1
    (1.4728, 0.7433, 1.55),
    (-500.0, 0.1895, None),
    (-4.4464, 0.2352, 1.67),
    (800.0, 0.2315, None),  # 5
    (-2.3858, 0.7523, 1.55),
    (-0.7118, 0.03, None),
    (3.1105, 0.4775, 1.55),
    (0.6717, 0.4201, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.4907, None),  # 11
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
