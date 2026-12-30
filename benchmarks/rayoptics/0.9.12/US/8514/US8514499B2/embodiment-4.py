"""Miniature camera lens, 6 elements, 5.52 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.23418, 0.000950135, -0.00646013, 0.0119657, -0.0165436, 0.0100436, -0.00362938),
    2: (-1.0, -0.0457747, 0.0468111, -0.0127142, -0.026742, 0.0239372, -0.0065151),
    4: (50.0, -0.0934539, 0.133853, -0.0754855, 0.00184707, 0.0235061, -0.00734566),
    5: (-37.2848, -0.0343796, 0.0842076, -0.0510469, 0.0148803, 0.00402, -0.000419098),
    6: (-1.0, -0.0881044, -0.00519092, -0.00233371, 0.00503008, -0.00559321, 0.00186088),
    7: (-1.0, -0.0544824, -0.0116818, 0.00216215, 0.00128034, -0.000376793, -1.46178e-05),
    8: (-1.77852, 0.147854, -0.186022, 0.122187, -0.0588349, 0.0167904, -0.00199536),
    9: (-0.474192, 0.0748663, -0.0583257, 0.0332244, -0.0151805, 0.00384141, -0.000340047),
    10: (-3.52008, -0.0886758, 0.0419462, -0.0140699, 0.00208031, -0.000147739, 4.4294e-06),
    11: (-8.42345, -0.0302719, 0.00327576, 0.00641188, -0.00329038, 0.000596324, -3.82576e-05),
    12: (-5.92639, -0.0390967, 0.00924067, -0.000726443, -8.44041e-08, 3.03434e-06, -1.3123e-07),
    13: (-9.35521, -0.0302174, 0.00575746, -0.00088099, 7.77184e-05, -3.54631e-06, 6.12582e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.01147, 0.681, 1.535),  # 1
    (-60.1769, 0.002, None),
    (0.0, 0.102, None),
    (-56.8469, 0.25, 1.634),
    (5.8496, 0.818, None),  # 5
    (-7.2506, 0.696, 1.544),
    (-10.5342, 0.511, None),
    (-1.37609, 0.28, 1.64),
    (-1.882, 0.05, None),
    (5.2013, 0.75, 1.544),  # 10
    (-1.97657, 0.408, None),
    (-8.8184, 0.464, 1.544),
    (1.89879, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.623, None),  # 15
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
