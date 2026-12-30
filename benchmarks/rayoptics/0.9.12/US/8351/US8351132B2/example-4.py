"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.905, 0.00132337, -0.000557899, -0.00143473, -0.00222137, 0.0, 0.0),
    3: (1.862, -0.0109219, -0.00804554, -0.00235317, -0.00118504, 0.0, 0.0),
    4: (0.002, -0.00366422, -0.0020123, -0.000531835, 0.000479498, 0.0, 0.0),
    5: (4.335, 0.00270899, -0.00113574, -0.00049026, 0.00180836, -0.000162478, 0.0),
    6: (10.316, -0.00727178, -0.000391332, 0.00154472, -0.00116789, 0.0, 0.0),
    7: (-0.141, 0.00142977, -0.0027727, -0.000635765, 3.1147e-05, 0.0, 0.0),
    8: (-2.148, -0.000289521, -0.00732016, 0.00230191, -0.00022467, 0.0, 0.0),
    9: (0.0, -0.0071269, -0.000353107, 0.000355327, -2.23638e-05, 0.0, 0.0),
    10: (-12.054, -0.0227895, 0.00294208, -0.000426294, 2.18443e-05, -9.57743e-09, -1.59351e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (2.315, 1.2, 1.53367),
    (-6.27, 0.08, None),
    (-58.293, 0.35, 1.6142),
    (3.746, 0.81, None),  # 5
    (-4.73, 0.61, 1.617),
    (-5.093, 0.66, 1.524),
    (-1.596, 0.67, None),
    (-4.354, 0.5, 1.53367),
    (2.797, 0.82, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.34, None),  # 12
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
