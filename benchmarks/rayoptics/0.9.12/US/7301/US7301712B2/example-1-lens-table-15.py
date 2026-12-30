"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-27.8001, -0.17921, 0.28337, -1.0853, 0.89415),
    3: (-2.9582, -0.1412, 0.0027136, -0.0038084, -0.014846),
    4: (0.0, 0.033297, -0.034902, 0.018527, -0.0020576),
    5: (-4.8798, -0.018292, 0.040871, -0.02415, 0.005424),
    6: (0.0, -0.071823, 0.026857, -0.0041832, -0.00045583),
    7: (-35.0647, -0.043006, 0.016318, -0.001538, -0.00041595),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-6.6854, 1.3215, 1.52542),
    (-0.7303, 0.1459, None),
    (-30.012, 0.6, 1.58423),
    (0.7826, 0.6381, None),  # 5
    (3.0717, 1.1734, 1.52542),
    (-3.9927, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.2812, None),  # 9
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
