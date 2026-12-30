"""Camera lens, 7 elements, 2.715 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.002476534, -3.47923e-05, 2.98606e-07, 1.12234e-09, 1.48213e-13),
    4: (0.0, 0.002630396, -2.71588e-05, 7.82635e-08, -1.37385e-08, 5.80338e-10),
    13: (0.18899425, -0.000812486, -2.48528e-05, -1.09049e-06, -6.10161e-09, -1.15192e-10),
    14: (1.3280726, -1.31042e-05, -4.92592e-05, -1.94446e-06, -1.001e-07, 5.68493e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.14014, 1.2, 1.651),  # 1
    (7.69289, 5.403, None),
    (-7.95251, 1.193, 1.5831),
    (-9.32706, 0.18, None),
    (-25.98132, 1.367, 1.618),  # 5
    (5.00627, 1.22, None),
    (46.46123, 4.237, 1.8081),
    (-11.65932, 1.595, None),
    (0.0, 1.485, None),
    (7.92902, 1.563, 1.9591),  # 10
    (4.48, 5.37, 1.5952),
    (-6.70364, 0.278, None),
    (5.61157, 2.881, 1.5831),
    (7.20542, 1.702, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 0.885, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.55, None),  # 18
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
