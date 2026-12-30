"""Folded mirror tele lens for a phone camera, 33.51 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-18.705, 0.0004118, -3.725e-05, 1.2033e-06, -1.6594e-08, -1.4839e-09, 8.9846e-11, -2.2322e-12, 2.7731e-14, -1.4051e-16),
    2: (4.5554, -0.00051446, 1.4524e-05, -6.4425e-07, 1.5148e-08, -2.0507e-10, 1.3745e-12, -1.4356e-16, 1.9717e-16, -2.3403e-18),
    4: (-0.4782, -6.3653e-05, 2.6534e-05, -1.1628e-06, 3.1736e-08, -4.8642e-10, 5.0752e-12, -4.536e-14, -3.1427e-16, 8.4028e-18),
    5: (0.26971, -1.0188e-05, -3.3581e-07, 3.3776e-07, -3.1263e-08, 1.4394e-09, -3.8641e-11, 6.2039e-13, -5.6159e-15, 2.2171e-17),
    6: (-0.4782, -6.3653e-05, 2.6534e-05, -1.1628e-06, 3.1736e-08, -4.8642e-10, 5.0752e-12, -4.536e-14, -3.1427e-16, 8.4028e-18),
    7: (4.5554, -0.00051446, 1.4524e-05, -6.4425e-07, 1.5148e-08, -2.0507e-10, 1.3745e-12, -1.4356e-16, 1.9717e-16, -2.3403e-18),
    8: (2.5237, -0.0021773, 0.0023894, -0.0073501, 0.010175, -0.0077121, 0.0034667, -0.00091682, 0.00013152, -7.8709e-06),
    9: (4.5554, -0.00051446, 1.4524e-05, -6.4425e-07, 1.5148e-08, -2.0507e-10, 1.3745e-12, -1.4356e-16, 1.9717e-16, -2.3403e-18),
    10: (0.21287, 0.017264, -0.063551, 0.21153, -0.39169, 0.45433, -0.33212, 0.14898, -0.037462, 0.0040642),
    11: (-0.88523, -0.0081997, 0.00058728, 0.00049331, -0.00048817, 0.00020691, -5.1756e-05, 7.7484e-06, -6.4244e-07, 2.2733e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.04449, 2.345, 1.497),  # 1
    (-34.04927, -0.429, None),
    (0.0, 3.183, None),
    (-9.74909, 0.551, 1.5163),
    (-14.02595, -0.551, "mirror"),  # 5
    (-9.74909, -2.754, None),
    (-34.04927, -1.908, 1.497),
    (-5.12324, 1.908, "mirror"),
    (-34.04927, 0.877, None),
    (-1.69959, 2.348, 1.902),  # 10
    (-3.46228, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.32, None),  # 13
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:11], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
