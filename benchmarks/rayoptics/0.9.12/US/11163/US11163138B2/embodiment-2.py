"""Miniature camera lens, 6 elements, 3.549 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.63445, -0.10907, 0.060514, -0.078145, -0.0063322, 0.016538, 0.036445, -0.07073),
    2: (-2.6483, -0.12656, 0.20772, -0.12512, -0.34043, 0.21742, 0.60626, -0.49017),
    3: (0.7596, -0.21744, 0.22067, -0.23524, -0.15391, 0.1614, 0.24376, -0.20536),
    4: (-0.035, -0.12475, 0.0064846, -0.0016541, 0.004931, -0.045163, -0.040953, 0.099215),
    5: (-4.9412, -0.19976, -0.0064359, -0.10233, 0.10649, 0.071316, -0.10957, 0.072995),
    6: (-0.79502, -0.09132, -0.12363, 0.012932, 0.093372, -0.020412, -0.097123, 0.085603),
    7: (0.0, -0.14344, 0.013053, -0.046723, -0.016357, 0.044476, 0.063541, -0.034556),
    8: (2.9082, -0.10289, 0.025967, 0.01157, -0.012355, 0.016103, 0.01216, 0.0012334),
    9: (-4.6749, -0.045931, -0.016602, -0.01317, 0.011133, 0.0013863, -0.0046093, -0.00061756),
    10: (-4.9252, 0.01369, -0.023572, 0.0015267, 0.0012735, 0.00064094, 0.00029433, -0.00020919),
    11: (-0.13218, -0.10337, 0.016917, 0.00030557, -6.2742e-05, -1.2232e-05, -1.0727e-05, 1.5639e-08),
    12: (-6.1717, -0.044171, 0.0092034, -0.0016257, 0.00012235, -2.1053e-05, -6.3081e-07, 5.0901e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.769, 0.215, 1.6713),  # 1
    (1.28, 0.042, None),
    (1.435, 0.561, 1.5445),
    (7.901, 0.155, None),
    (2.049, 0.251, 1.4875),  # 5
    (2.732, 0.372, None),
    (-3.859, 0.352, 1.7972),
    (-2.39, 0.395, None),
    (-0.743, 0.222, 1.6613),
    (-1.051, 0.035, None),  # 10
    (1.487, 0.981, 1.5352),
    (1.391, 0.81, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
