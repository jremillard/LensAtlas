"""Miniature camera lens, 4 elements, 1.92 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-5.028, 0.57787, 12.142, -373.43, 6027.4, -59433.0, 364650.0, -1360100.0, 2823700.0, -2504500.0, 3747.9, 10982.0, -122220.0, -54294.0, 0.0),
    3: (-47.502, 0.29398, -5.9956, 122.54, -2089.2, 21410.0, -134970.0, 509680.0, -1060100.0, 935360.0, -1142.0, 4902.2, -45071.0, 40523.0, 0.0),
    4: (80.231, -0.8372, 2.8252, -124.37, 1660.7, -12974.0, 61738.0, -181810.0, 320250.0, -265590.0, -1618.8, 8825.6, 39656.0, 166960.0, 0.0),
    5: (-1.3339, -0.10315, 0.55124, -67.201, 858.91, -5831.0, 23690.0, -57797.0, 79036.0, -46414.0, -26.407, -96.217, -99.948, -525.74, 0.0),
    6: (-12.483, 0.13306, -1.5736, -17.712, 320.6, -1858.7, 5594.3, -9426.4, 8483.3, -3213.0, -40.112, 0.0, 0.0, 0.0, 0.0),
    7: (-1.0227, -0.42667, 1.4354, 17.976, -194.33, 879.81, -2078.2, 2687.4, -1815.0, 502.74, -0.25935, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0031, -3.121, 8.4316, -16.842, 8.9256, 75.376, -293.21, 583.84, -754.49, 671.78, -417.48, 178.42, -50.074, 8.3194, -0.62052),
    9: (-1.0012, -3.8465, 13.039, -40.085, 100.01, -194.71, 291.11, -331.27, 284.39, -181.95, 85.094, -28.17, 6.2404, -0.82858, 0.049804),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.11, None),  # 1
    (0.901, 0.29, 1.54),
    (2.347, 0.223, None),
    (10.82, 0.184, 1.67),
    (6.818, 0.15, None),  # 5
    (-1.156, 0.38, 1.54),
    (-0.71, 0.113, None),
    (0.711, 0.25, 1.54),
    (0.466, 0.358, None),
    (0.0, 0.145, 1.52),  # 10
    (0.0, 0.411, None),  # 11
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
