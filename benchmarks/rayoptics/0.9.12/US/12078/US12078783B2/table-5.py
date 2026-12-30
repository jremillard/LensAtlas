"""Wide-angle lens, 5 elements, 1.63 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    1: (-99.0, 0.36683, 0.85438, -11.549, 70.477, -273.77, 721.34, -1314.9, 1659.1, -1422.2, 790.2, -256.55, 36.911),
    2: (1.1155, 0.77091, 0.91592, -15.246, 60.413, 526.66, -8431.5, 55604.0, -220480.0, 557030.0, -877210.0, 782670.0, -300930.0),
    4: (79.3846, -0.94582, 108.32, -9101.9, 454020.0, -14630000.0, 317400000.0, -4728300000.0, 48455000000.0, -335600000000.0, 1500100000000.0, -3905100000000.0, 4495900000000.0),
    5: (1.1272, 0.66942, -37.896, 947.78, -15294.0, 163670.0, -1194700.0, 6024300.0, -20936000.0, 49077000.0, -73782000.0, 63837000.0, -23956000.0),
    6: (45.282, -0.013311, -3.5804, 22.913, 314.58, -8071.7, 80680.0, -474210.0, 1783700.0, -4355700.0, 6699300.0, -5908100.0, 2280600.0),
    7: (4.5428, -0.018277, -2.1614, 19.527, -103.68, 335.85, -552.05, -151.55, 2812.4, -6261.6, 7042.4, -4180.3, 1043.3),
    8: (-99.0, 0.48036, -2.7055, 1.065, 79.244, -568.37, 2129.9, -5025.8, 7847.8, -8127.0, 5380.7, -2064.9, 349.63),
    9: (-2.3386, 0.58155, -4.0503, 10.427, -0.67119, -75.18, 251.92, -462.51, 550.39, -434.44, 219.45, -64.131, 8.236),
    10: (-0.9864, 0.092373, -3.6724, 13.05, -27.294, 38.174, -37.221, 25.701, -12.53, 4.2159, -0.93, 0.12075, -0.006974),
    11: (-0.8879, -0.95127, 0.77864, -0.1534, -0.6961, 1.1065, -0.89721, 0.46011, -0.15646, 0.03518, -0.0050197, 0.00041055, -1.4602e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-57.52, 0.3923, 1.55),  # 1
    (3.0293, 0.4143, None),
    (0.0, 0.0103, None),
    (4.4124, 0.6557, 1.55),
    (-1.1925, 0.0771, None),  # 5
    (-5.3628, 0.23, 1.68),
    (4.2531, 0.1454, None),
    (500.0, 0.6957, 1.55),
    (-0.9364, 0.03, None),
    (1.3771, 0.5185, 1.67),  # 10
    (0.7049, 0.6439, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.161, None),  # 13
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
