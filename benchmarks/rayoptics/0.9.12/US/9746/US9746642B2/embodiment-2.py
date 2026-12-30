"""Miniature camera lens, 5 elements, 4.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.20315, -0.0095962, 0.025612, -0.09601, 0.12328, -0.093204, 0.021965),
    3: (-56.074, 0.0029209, -0.044636, -0.029317, 0.10071, -0.12323, 0.047504),
    5: (-19.017, 0.061862, -0.018169, 0.0063174, 0.036842, -0.022048, -0.0082438),
    6: (104.52, -0.099797, 0.011186, 0.097518, -0.11215, 0.1097, -0.036851),
    7: (-47.499, -0.1304, 0.036126, 0.060222, -0.074471, 0.043033, -0.0088532),
    8: (-20.48, 0.0087344, -0.06094, 0.057502, -0.014889, -0.015116, 0.00607),
    9: (1.2381, 0.1154, -0.082993, 0.05323, -0.0041508, -0.0087576, 0.0030761),
    10: (-10.311, -0.1153, 0.010341, 0.0057125, -0.00072556, -9.8304e-05, 1.4873e-05),
    11: (-4.1487, -0.083146, 0.024856, -0.0060823, 0.00091557, -8.0681e-05, 3.6922e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.21, None),  # 1
    (1.8085, 0.7666, 1.5441),
    (-6.1795, 0.0955, None),
    (0.0, 0.28, 1.6416),
    (2.6727, 0.341, None),  # 5
    (-10.0181, 0.5092, 1.5441),
    (-2.9808, 0.1575, None),
    (-2.0563, 0.4, 1.6416),
    (-2.2614, 0.5007, None),
    (2.281, 0.6898, 1.5348),  # 10
    (1.3667, 0.2696, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.6878, None),  # 13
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
