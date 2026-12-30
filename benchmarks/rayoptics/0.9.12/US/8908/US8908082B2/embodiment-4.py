"""Miniature camera lens, 4 elements, 3 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-7.1413825, -0.13503046, 1.5761374, -3.5506684, 1.7536923, 5.1380606, -5.7846922, -7.7399666, 7.24869),
    3: (0.0, -0.11743467, 0.9162032, -4.9679638, 11.71666, -13.919687, 4.0816701, 1.8004068, 0.16935799),
    4: (0.0, 0.0058780175, 0.6394349, 0.68345975, -3.3923984, 2.8135266, 14.167893, -35.705608, 23.930657),
    5: (0.0, -0.12545631, 1.5167715, -2.0973257, 0.12364342, 5.9556622, -2.8125153, -8.5109313, 6.7170088),
    6: (-11.000009, -0.18170104, 1.1866757, -3.7487709, 5.1241161, -1.523273, -2.012331, 1.4432547, -0.13142869),
    7: (5.3387936, -0.0070760685, -0.12015574, -0.040846597, -0.12665135, 0.65411669, -0.49701078, -0.16688994, 0.55154123),
    8: (0.0, 0.39025041, -2.789901, 3.5196561, -1.8316614, -0.89288531, 0.24315582, 1.3641001, -0.64213737),
    9: (-11.0, 0.029580196, -0.87580076, 0.93075821, -0.39589102, 0.012287868, 0.015629179, 0.045319703, -0.022600383),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (1.136, 0.365, 1.536228),
    (-172.13, 0.08, None),
    (-1.351, 0.3, 1.639891),
    (-3.235, 0.08, None),  # 5
    (2.849, 0.45, 1.536228),
    (-6.367, 0.929, None),
    (-3.033, 0.3, 1.536228),
    (1.66, 0.2, None),
    (0.0, 0.23, 1.51633),  # 10
    (0.0, 0.272, None),  # 11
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
