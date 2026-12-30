"""Miniature camera lens, 6 elements, 4.77 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5255, 0.14738, -0.065848, -0.042875, 0.23771, -0.38489, 0.34869, -0.18621, 0.054686, -0.0068804),
    2: (2.1523, -0.061396, 0.025482, 0.11091, -0.32031, 0.44902, -0.38247, 0.19757, -0.056599, 0.006808),
    3: (75.3359, -0.12448, 0.19986, -0.22338, 0.41122, -0.74491, 0.85981, -0.57291, 0.2038, -0.030091),
    4: (2.1007, -0.08085, 0.20126, -0.35984, 1.0999, -2.5887, 3.7938, -3.2725, 1.5303, -0.29718),
    5: (98.6705, -0.09826, 0.15384, -0.62319, 1.5593, -2.4305, 2.236, -1.1022, 0.21458, 0.0071636),
    6: (0.0, -0.14797, 0.074831, 0.045009, -0.3871, 0.76025, -0.86504, 0.59549, -0.2242, 0.034863),
    7: (0.0, -0.22751, 0.15829, -0.24012, 0.49511, -0.71608, 0.57291, -0.2297, 0.03688, -0.00043905),
    8: (-49.3904, -0.16644, 0.07286, -0.08145, 0.17638, -0.24545, 0.19091, -0.082556, 0.018754, -0.0017517),
    9: (0.0, -0.014196, -0.078139, 0.10694, -0.12631, 0.10432, -0.055555, 0.017694, -0.003001, 0.00020667),
    10: (-1.3908, 0.025717, -0.033816, 0.023501, -0.019708, 0.01366, -0.0051628, 0.0010343, -0.00010486, 4.2466e-06),
    11: (-0.7802, -0.17218, 0.10369, -0.059885, 0.028296, -0.0083042, 0.0014628, -0.00015232, 8.6848e-06, -2.0965e-07),
    12: (-16.7663, -0.075849, 0.029137, -0.008432, 0.0012962, -1.7363e-06, -3.6676e-05, 6.283e-06, -4.5028e-07, 1.22e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7437, 0.7902, 1.55),  # 1
    (7.3467, 0.1215, None),
    (13.9413, 0.2446, 1.67),
    (4.3413, 0.3474, None),
    (18.6691, 0.5135, 1.55),  # 5
    (18.436, 0.1351, None),
    (14.6239, 0.2808, 1.67),
    (19.4945, 0.3832, None),
    (-100.0, 0.5442, 1.55),
    (-2.372, 0.5758, None),  # 10
    (-5.5187, 0.5106, 1.55),
    (2.452, 0.648, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3023, None),  # 14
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
