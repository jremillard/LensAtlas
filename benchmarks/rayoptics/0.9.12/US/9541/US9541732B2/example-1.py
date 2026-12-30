"""Miniature camera lens, 6 elements, 2.51 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.64792572, 0.028203772, 0.058910419, -0.17879513, 0.25612399, -0.340305, 0.0, 0.0),
    2: (9479.5184, 0.059899162, -0.098075302, 0.16444667, -0.41216827, 0.28278734, 0.0, 0.0),
    4: (2774.2255, 0.10285113, 0.091544585, -0.19913176, 0.067842274, 0.57959563, 0.0, 0.0),
    5: (-2.7893827, 0.10284007, 0.24077372, 0.20245749, -1.945753, 4.0527287, 0.0, 0.0),
    6: (109.9663, -0.1505787, -0.19784138, 0.36592, -0.97471536, -1.7098358, 0.0, 0.0),
    7: (185.21709, -0.2167701, -0.21074487, 0.088975027, -0.69547601, -0.16501388, 0.0, 0.0),
    8: (8800.3421, -0.43063913, -0.35136197, 0.26625323, 0.08552563, -1.2425585, 0.0, 0.0),
    9: (-11688.68, -0.38398251, -0.14595329, 0.092121788, 0.13811854, -0.27146665, 0.0, 0.0),
    10: (-133205.44, -0.12737507, -0.25125415, 1.6261524, -5.4370026, 9.0218397, -7.6639312, 2.0907358),
    11: (-5.0458503, -0.16515105, 0.01944951, 0.59778785, -0.59922674, -0.1644325, 0.36303908, -0.10627777),
    12: (-2.5237781, -0.56866581, 0.74723635, -0.71023498, 0.26199286, 0.056037545, 0.072432743, -0.082368651),
    13: (-14.032976, -0.29180975, 0.36475182, -0.31727123, 0.16973976, -0.062203415, 0.014910847, -0.0016781164),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1903, 0.4184, 1.544),  # 1
    (-90.2819, 0.06, None),
    (0.0, 0.0186, None),
    (36.9907, 0.17, 1.65),
    (2.3473, 0.1081, None),  # 5
    (6.985, 0.49, 1.544),
    (-10.4005, 0.077, None),
    (99.5266, 0.1749, 1.65),
    (-99.0472, 0.2012, None),
    (88.2882, 0.4997, 1.544),  # 10
    (-0.9316, 0.2069, None),
    (-1.4559, 0.1809, 1.544),
    (1.2636, 0.25, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.1483, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
