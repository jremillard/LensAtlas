"""Miniature camera lens, 6 elements, 3.114 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.75312, 0.00665065, 0.141552541, -0.443243015, 0.765974725, -0.726875719, 0.359784795, -0.077063516, -0.00458131, 0.003829661),
    2: (-9.9992e+39, -0.09790299, 0.888040337, -2.792881412, 3.786462687, -1.663721001, -1.278263263, 1.746875492, -0.704610087, 0.097731063),
    3: (99.0, 0.100936334, 0.059466903, -0.811533211, 1.787799272, -1.925581009, 1.174121013, -0.347123189, -0.014288957, 0.025408101),
    4: (22.031, -0.087929994, 1.145759063, -5.0615705, 13.45732215, -23.34702255, 26.61907028, -19.12516108, 7.819551917, -1.381620072),
    5: (4200.0, 0.205359083, -2.004067232, 7.857311858, -18.16389746, 26.83867058, -25.77041147, 15.56287994, -5.365135299, 0.804593131),
    6: (-1202.9, 0.336946978, -4.614509167, 21.78260336, -58.75285444, 97.88512745, -101.9921804, 64.42639388, -22.494848, 3.326538419),
    7: (-143.07, -0.67118627, 3.728205753, -14.36197173, 32.57974263, -45.76538769, 40.18784238, -21.42799833, 6.324007639, -0.790194318),
    8: (14987000.0, -0.314178129, 0.052275713, 0.228184742, -0.579014751, 0.497876187, -0.101045472, -0.05868208, 0.028090908, -0.00313377),
    9: (-6.9091, -0.354145577, 0.307806255, -0.467857624, 0.464926828, -0.287705667, 0.136932326, -0.047664185, 0.009699121, -0.000822536),
    10: (3.7536, 0.100024838, -0.787729035, 1.670548788, -1.880794, 1.212739977, -0.448998769, 0.088864029, -0.00743, 5.4e-05),
    11: (-0.34257, -2.447632758, 5.233377588, -5.746007954, 4.149506591, -2.08, 0.724, -0.165, 0.0223, -0.00134),
    12: (-9.4492, -4.54045601, 13.69830754, -19.47062514, 7.630104675, 14.6, -23.0, 13.4, -3.26, 0.185),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.168, 0.595, 1.5444),  # 1
    (-44.85, 0.068, None),
    (-10.307, 0.199, 2.6),
    (5.003, 0.157, None),
    (-3397.361, 0.173, 1.615),  # 5
    (-10257.95, 0.201, None),
    (2.928, 0.166, 1.6497),
    (-3703.468, 0.288, None),
    (2.807, 0.357, 1.5444),
    (-7.557, 0.592, None),  # 10
    (-3.435, 0.332, 1.5352),
    (1.656, 0.2, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.336, None),  # 14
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
