"""Miniature camera lens, 6 elements, 4.08 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.17564, -0.015020124, -0.001050961, -0.014416813, 0.014254611, -0.009185454, 0.002820872, -0.001754603),
    2: (-0.51643, -0.036789335, -0.002120834, 0.000210861, -0.00494603, -0.010629584, 0.005663991, -0.003333911),
    3: (-6.0117, 0.034526911, -0.040866897, 0.002038626, 0.036838851, -0.065316356, 0.029535997, -0.00676134),
    4: (34.63, -0.044530989, -0.028820022, -0.029681248, 0.054072892, -0.061820498, 0.024146665, -0.001713697),
    5: (-28.088, -0.085044444, -0.042518323, -0.054542704, -0.005353482, 0.026540803, 0.003642263, -0.002208372),
    6: (-15.276, -0.056347231, 0.041473329, -0.14083409, 0.15075712, -0.087561209, 0.020703839, 0.000659327),
    7: (4.085, -0.028261371, 0.04000153, 0.068906139, -0.056470089, -0.011519018, 0.021720251, -0.004461413),
    8: (-0.30589, 0.012699457, -0.036894483, 0.053990226, -0.037505527, 0.016258627, -0.002344397, 0.000362882),
    9: (-6.9322, 0.008971686, -0.18593235, 0.36558026, -0.43559152, 0.3031406, -0.110669, 0.016047923),
    10: (-2.127, -0.15330517, 0.24374957, -0.25756315, 0.17090398, -0.063925978, 0.0123, -0.000961),
    11: (-7.3577, -0.15330517, 0.029966727, -0.002063102, -0.000259275, 1.42e-05, 7.18e-06, -6.98e-07),
    12: (-7.4083, -0.11333795, 0.017254151, -0.002916133, 0.000305115, -1.7e-05, 4.2e-07, -1.07e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.806, 0.355, 1.5632),  # 1
    (1.923, 0.098, None),
    (2.141, 0.544, 1.514),
    (8.339, 0.308, None),
    (8.219, 0.225, 1.6131),  # 5
    (8.204, 0.269, None),
    (-3.061, 0.506, 1.6808),
    (-1.653, 0.071, None),
    (-1.556, 0.364, 2.0949),
    (-3.445, 0.243, None),  # 10
    (1.348, 0.692, 2.1007),
    (1.295869, 0.809, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.788, None),  # 14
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
