"""Camera lens, 6 elements, 4.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0038444001, -0.0016880696, 0.00049899074, -0.00079641989, -0.00015393923, 4.6680872e-05, 4.2993358e-06, 7.4751279e-06),
    7: (-1.0, 0.0017341693, -0.001678171, -0.0030495442, 0.00064564541, 0.00026349095, -0.00017523183, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 0.0019672471, -0.0060058823, 0.00064641903, -0.00016514924, -3.5178468e-05, 5.1998701e-05, 1.3371904e-05, -1.0188984e-05),
    10: (-1.0, 0.0016253022, 0.003747014, 0.0001039951, -0.00023240832, -7.5074868e-05, 3.8040097e-05, 0.0, 0.0),
    11: (-1.0, -0.0031467182, 0.0088404977, 0.001185722, -0.0021783468, -0.00091765037, 0.00036108998, 0.0, 0.0),
    12: (-1.0, -0.016224325, 0.01587347, -0.0055682903, -0.0016239146, -0.00019936153, 0.0001615191, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-40.0278, 1.00005, 1.755),  # 1
    (3.3804, 1.49671, None),
    (8.2877, 3.7, 1.8348),
    (-5.4766, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-5.6053, 0.7, 1.6336),
    (7.3258, 0.15, None),
    (3.8947, 2.30004, 1.5339),
    (-4.1784, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-12.0111, 0.6, None),
    (-13.6641, 0.70002, 1.6336),
    (0.0, 3.0, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.35443, None),  # 15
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
