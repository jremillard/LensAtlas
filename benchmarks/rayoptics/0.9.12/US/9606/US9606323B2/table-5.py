"""Miniature camera lens, 6 elements, 4.542 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.018889, 0.000459, -0.000479, -0.00931, 0.010572, -0.003179),
    2: (-99.99, 0.029194, -0.017686, 0.003616, -0.001564, -0.003267),
    3: (-15.90826, -0.02008, 0.044727, -0.03728, 0.006593, 0.008092),
    4: (-5.052966, 0.053238, 0.007489, 0.020637, -0.007657, 0.001185),
    5: (0.0, -0.00762, -0.005881, 0.012904, 0.004372, 0.009936),
    6: (0.0, -0.04351, -0.00757, 0.004829, 0.000741, -0.008274),
    7: (-21.12385, -0.07273, -0.027775, -0.00399, -0.00077, 6.8e-05),
    8: (0.0, -0.01169, -0.067131, 0.044502, -0.030672, 0.015898),
    9: (-18.42242, 0.062255, -0.065276, 0.009882, -0.005958, 0.00499),
    10: (0.187003, 0.136916, -0.074376, 0.014403, 0.000419, -0.00038),
    11: (-12.59143, -0.06076, 0.004494, 0.001467, -0.0002, -3e-06),
    12: (-6.346325, -0.04062, 0.00824, -0.00175, 0.000244, -2.2e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.725, 0.638, 1.535),  # 1
    (-28.049, 0.025, None),
    (3.657, 0.26, 1.635),
    (1.646, 0.282, None),
    (11.587, 0.483, 1.535),  # 5
    (20.7667, 0.289, None),
    (7.532, 0.369, 1.535),
    (23.697, 0.457, None),
    (-1.75, 0.397, 1.635),
    (-2.37, 0.025, None),  # 10
    (1.66, 0.875, 1.535),
    (1.463, 0.331, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.669, None),
    (0.0, -0.002614, None),  # 15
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
