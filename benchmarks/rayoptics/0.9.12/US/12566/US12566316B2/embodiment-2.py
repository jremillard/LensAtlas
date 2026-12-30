"""Miniature camera lens, 6 elements, 2.536 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-37.976, 0.022147, -0.0036269, 0.00045276, -3.8038e-05, 1.9681e-06, -5.6173e-08, 6.7052e-10, 0.0, 0.0),
    2: (11.1, 0.12575, -0.13147, 0.22529, -0.27239, 0.2351, -0.13935, 0.053565, -0.011805, 0.0011017),
    3: (78.343, -0.084587, 0.3612, -4.6832, 32.517, -139.05, 368.48, -587.15, 512.93, -188.16),
    4: (31.411, -0.20733, 0.14941, -0.1722, 0.063148, 0.26712, -0.54779, 0.48097, -0.20651, 0.034919),
    5: (-6.0293, -0.10643, 0.11629, -0.17459, 0.19262, -0.13521, 0.062148, -0.018098, 0.0030118, -0.00021762),
    6: (30.636, 0.085476, -0.67517, 1.2774, -1.3875, 0.95517, -0.42294, 0.11624, -0.017912, 0.0011754),
    7: (-90.0, 0.063986, -0.76728, 1.3226, -1.192, 0.65234, -0.22019, 0.042711, -0.0038797, 7.2347e-05),
    8: (-24.914, -0.035656, -0.20476, 0.3174, -0.2203, 0.090928, -0.023817, 0.0038923, -0.00036006, 1.4292e-05),
    9: (-7.7201, 0.017973, -0.013079, -0.006978, 0.0064655, -0.0019881, 0.00032555, -3.0813e-05, 1.6003e-06, -3.5331e-08),
    10: (-44.956, -0.038755, 0.10467, -0.097352, 0.04674, -0.01338, 0.0023749, -0.00025651, 1.5407e-05, -3.931e-07),
    11: (-3.0692, -0.2295, 0.024054, 0.062008, -0.044129, 0.014791, -0.0028261, 0.00031059, -1.8144e-05, 4.3421e-07),
    12: (-1.228, -0.22015, 0.089743, -0.023615, 0.0041597, -0.0004844, 3.6038e-05, -1.6257e-06, 4.0169e-08, -4.1521e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.953, 0.802, 1.5267),  # 1
    (5.673, 1.302, None),
    (25.778, 1.0, 1.5444),
    (-6.943, 0.172, None),
    (2.659, 1.105, 1.5267),  # 5
    (-9.791, 0.04, None),
    (9.629, 0.283, 1.67),
    (2.738, 0.168, None),
    (1.428, 0.735, 1.5346),
    (4.283, 1.146, None),  # 10
    (2.837, 0.464, 1.64),
    (1.68, 0.28, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.559, None),  # 14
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
