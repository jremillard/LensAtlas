"""Miniature camera lens, 4 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-10.2724816, -0.12738727, 1.8639758, -2.0491175, -6.3643957, 17.666027, -3.0776734, -37.425345, 31.097906),
    2: (-1.0, -0.079048807, 0.3548392, -5.028853, 18.689251, -38.20475, 28.385532, 16.427506, -25.175458),
    4: (-1.0, 0.057649121, -0.87865599, 4.9040501, -11.430925, 7.2320134, 38.045783, -90.152981, 62.365363),
    5: (-1.0, -0.015797904, -0.51352045, 2.0820733, -2.8434707, 8.4194806, -4.6913596, -16.371357, 17.503857),
    6: (-11.000009, -0.11422975, 0.44595608, -4.2940008, 14.41747, -15.04241, -7.2167769, 24.602204, -13.482195),
    7: (-4.9171073, -0.04536337, -0.044560949, 0.7435967, -2.4741448, 3.0220403, -0.16301019, -1.078105, 0.021930205),
    8: (0.0, 2.4416641, -12.557948, 27.065242, -32.291753, 22.328068, -12.357241, 6.7483387, -1.7751829),
    9: (-7.867877, 1.3744549, -5.4070313, 7.3919687, -4.2480912, -0.019600168, 0.75477518, 0.048460586, -0.11886476),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.018, 0.336, 1.536228),  # 1
    (5.965, 0.01, None),
    (0.0, 0.08, None),
    (-2.188, 0.3, 1.639891),
    (-69.423, 0.08, None),  # 5
    (1.737, 0.45, 1.536228),
    (46.504, 0.974, None),
    (-1.26, 0.3, 1.536228),
    (5.888, 0.478, None),  # 9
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
