"""Camera lens, 9 elements, 1 mm, f/2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 0.0126753, -0.002694042, 0.0003435277, -2.269133e-05, 6.097231e-07),
    6: (0.508013, -0.0002116811, 0.0004683411, -0.001620635, 0.0003962316, -3.572389e-05),
    9: (0.0, -0.005921841, 0.0003272198, -9.159826e-05, 8.775424e-06, -4.019e-07),
    10: (0.0, 0.001583485, 0.000269517, -0.0001174697, 1.640111e-05, -8.833155e-07),
    16: (0.0, -0.01087532, 0.002683186, -0.0006346689, 7.804992e-05, -5.080364e-06),
    17: (0.0, 0.00762178, 0.0002248384, 0.0001835027, -5.431645e-06, -6.679681e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.172, 1.66, 1.5168),  # 1
    (11.448, 1.38, None),
    (13.525, 1.46, 1.83481),
    (3.78, 2.37, None),
    (-10.864, 0.59, 1.73905),  # 5
    (3.06, 1.72, None),
    (-3.724, 0.55, 1.497),
    (7.557, 0.32, None),
    (3.807, 1.93, 1.8047),
    (-6.872, 0.28, None),  # 10
    (0.0, 5.52, 2.00069),
    (0.0, 0.76, None),
    (4.84, 1.82, 1.72916),
    (-2.759, 0.48, 1.84666),
    (6.591, 0.19, None),  # 15
    (3.668, 2.23, 1.68946),
    (-3.48, 0.85, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.3, None),
    (0.0, 0.5, 1.5168),  # 20
    (0.0, 0.5, None),  # 21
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
