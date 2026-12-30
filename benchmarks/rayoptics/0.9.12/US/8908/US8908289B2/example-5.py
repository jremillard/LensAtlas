"""Miniature camera lens, 5 elements, 4.392 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.6107932, 0.0, 0.02428613, 0.0, -0.001848037, 0.0, 8.977338e-05, 0.0, -6.572286e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.184769, 0.0, 0.02332814, 0.0, 0.002745246, 0.0, -0.0003554416, 0.0, -0.0001473054, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4098963, -0.003971974, 0.003570397, -0.005235463, 0.005563884, 0.004441802, -0.01235852, 0.0002355361, 0.01551463, -0.0007480081, -0.01080126, 0.0001105417, 0.003759198, 0.0003082359, -0.0006983956),
    4: (8.99999999993e-06, -0.007428815, -0.005467199, -0.009263358, 0.007396633, 0.005451319, 0.00101367, -0.002699983, -0.002378179, 0.001204678, 0.001159315, -3.419068e-05, -0.0008956651, 0.0002656654, 0.0),
    6: (-0.9368988, 0.0, -0.03829015, 0.0, 0.08738743, 0.0, -0.03531131, 0.0, -0.02565177, 0.0, 0.008578194, 0.0, 0.05590527, 0.0, -0.04521175),
    7: (-0.7893684, 0.0, -0.09502098, 0.0, 0.1579883, 0.0, -0.1111214, 0.0, 0.07655667, 0.0, -0.02914876, 0.0, -0.003530397, 0.0, 0.005444274),
    8: (-0.3896739, 0.0, -0.1337089, 0.0, 0.07540084, 0.0, -0.04236354, 0.0, 0.01060092, 0.0, 0.001606645, 0.0, -0.002337278, 0.0, 0.0006467468),
    9: (-0.869991, 0.0, -0.02835569, 0.0, -0.01753996, 0.0, 0.01600633, 0.0, -0.004804559, 0.0, -0.001459053, 0.0, 0.0009913261, 0.0, -0.0001316843),
    10: (-35.79209, 0.0, -0.1677785, 0.0, 0.05048808, 0.0, -0.001442422, 0.0, -0.00189774, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-26.69436, 0.0, -0.07601736, 0.0, 0.01427084, 0.0, -0.0006990032, 0.0, -0.0001607618, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.8902, 0.5, 1.6317),  # 1
    (-12.6617, 0.2, None),
    (1.7281, 1.399, 1.5311),
    (-11.7659, 0.35, None),
    (0.0, 0.253, None),  # 5
    (-2.0367, 0.52, 1.6317),
    (-5.4404, 0.345, None),
    (2.6439, 0.662, 1.5311),
    (19.8537, 0.601, None),
    (-7.311, 0.495, 1.5311),  # 10
    (3.1368, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.089, None),  # 13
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
