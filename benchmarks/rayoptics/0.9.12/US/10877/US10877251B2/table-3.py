"""Wide-angle lens, 6 elements, 1.043 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.057087, -0.012503, 0.0010475, -3.1371e-05, 0.0),
    4: (-0.648534, 0.09624, 0.053265, -0.017074, -0.0035952, 0.0),
    5: (0.0, 0.0061131, -0.0034309, 0.00055502, -0.0023927, 0.0),
    6: (0.0, -0.0010565, -0.0011826, -0.0045452, 0.0016221, 0.0),
    8: (0.0, 0.017645, -0.026672, 0.019276, -0.012335, 0.0),
    9: (0.0, 0.15236, -0.011611, -0.054865, 0.04843, 0.0),
    10: (0.0, -0.023043, 0.085398, -0.09933, 0.055748, 0.0),
    11: (0.0, -0.15042, 0.081235, -0.028047, 0.0046201, 0.0),
    12: (0.0, -0.058688, 0.0074576, 0.0015404, -0.00067885, 0.0),
    13: (0.0, 0.049034, 0.016392, -0.0084277, 0.0020683, 2.9353e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.333, 1.3, 1.589),  # 1
    (3.5, 1.506, None),
    (788.466, 0.75, 1.544),
    (1.353, 1.823, None),
    (631.848, 1.1, 1.64),  # 5
    (-3.925, 0.6, None),
    (0.0, 0.3, None),
    (2.618, 1.074, 1.544),
    (-1.287, 0.1, None),
    (-1.594, 0.6, 1.64),  # 10
    (2.04, 0.102, None),
    (2.138, 1.531, 1.544),
    (-1.829, 1.112, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.3, None),  # 15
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
