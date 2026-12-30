"""Lithography lens for 248 nm, NA 0.65, 5 times smaller, example 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, 2.721858e-08, 4.440914e-12, -8.681652e-16, 1.0727e-19, -1.000243e-23, 5.03782e-28),
    13: (0.0, 2.261111e-08, 5.977927e-12, -5.548672e-16, 3.420032e-20, -4.415014e-25, 0.0),
    29: (0.0, 5.769079e-09, 2.101907e-12, -7.945428e-17, 1.130602e-21, 0.0, 0.0),
    32: (0.0, 3.262461e-09, -9.342932e-14, 5.248637e-18, 1.913566e-21, 0.0, 0.0),
    47: (0.0, -1.593367e-08, -4.300366e-12, -1.64685e-16, 1.952807e-20, -6.144185e-25, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (649.023, 13.5, 1.5085),  # 1
    (361.369, 6.186, None),
    (546.492, 26.671, 1.5085),
    (-431.31, 1.0, None),
    (359.52, 26.096, 1.5085),  # 5
    (-820.769, 1.0, None),
    (225.399, 26.802, 1.5085),
    (-8079.599, 1.0, None),
    (182.351, 11.501, 1.5085),
    (106.062, 34.137, None),  # 10
    (-381.425, 12.568, 1.5085),
    (-204.664, 6.416, None),
    (-865.043, 9.0, 1.5085),
    (160.025, 38.823, None),
    (-155.689, 9.0, 1.5085),  # 15
    (173.836, 25.571, None),
    (-132.366, 10.0, 1.5085),
    (285.824, 45.894, None),
    (-825.232, 23.754, 1.5085),
    (-232.487, 1.0, None),  # 20
    (2752.665, 44.004, 1.5085),
    (-201.176, 1.0, None),
    (-17158.009, 26.677, 1.5085),
    (-371.311, 1.0, None),
    (236.005, 45.827, 1.5085),  # 25
    (-936.533, 1.0, None),
    (409.539, 20.925, 1.5085),
    (4743.41, 43.481, None),
    (-318.982, 10.5, 1.5085),
    (159.949, 37.876, None),  # 30
    (-188.248, 10.5, 1.5085),
    (275.952, 58.22, None),
    (-417.384, 30.81, 1.5085),
    (-279.212, 2.737, None),
    (1910.775, 30.56, 1.5085),  # 35
    (-315.325, 1.0, None),
    (599.552, 38.938, 1.5085),
    (-356.838, 14.606, None),
    (-226.758, 23.0, 1.5085),
    (-336.419, 1.0, None),  # 40
    (296.645, 40.976, 1.5085),
    (-1194.936, 1.0, None),
    (231.667, 27.972, 1.5085),
    (654.096, 1.0, None),
    (154.516, 27.018, 1.5085),  # 45
    (281.664, 55.351, None),
    (228.126, 38.104, 1.5085),
    (601.95, 34.999, None),  # 48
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
