"""Miniature camera lens, 6 elements, 5.55 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.03044862, -0.01486449, 0.08359853, -0.2547581, 0.4591043, -0.5131651, 0.3577432, -0.1515698, 0.03567434, -0.003582858),
    3: (0.6559263, -0.05192397, 0.01731479, 0.006026117, 0.01760693, -0.06721573, 0.08155421, -0.05084632, 0.01642907, -0.002185601),
    4: (6.434472, -0.07285507, 0.04654693, 0.008681632, 0.01821012, -0.09598325, 0.1246424, -0.07984563, 0.02644484, -0.003633761),
    5: (0.0, -0.02715665, 0.04182863, -0.04915365, 0.2225246, -0.4813381, 0.5624335, -0.3738868, 0.1341842, -0.0201232),
    6: (0.0, -0.03991599, -0.04744291, 0.1618143, -0.2719112, 0.2239197, -0.06718839, -0.02428702, 0.02160995, -0.00385901),
    7: (0.0, -0.07414542, 0.08854721, -0.1785495, 0.2421572, -0.2182142, 0.123387, -0.04103318, 0.006965889, -0.0003875577),
    8: (-2.375564, -0.06698946, -0.008468068, 0.03795149, -0.03082981, 0.009654828, 0.0007197293, -0.001460135, 0.0003946512, -3.46964e-05),
    9: (-2.48687, -0.0449937, -0.04123342, 0.06890558, -0.05512078, 0.02714007, -0.008536105, 0.001655808, -0.0001785677, 8.132114e-06),
    10: (0.0, 0.02398777, -0.03236278, 0.01149586, -0.001586741, -0.0003349984, 0.0001894882, -3.377424e-05, 2.760149e-06, -8.73465e-08),
    11: (-6.053686, -0.008599449, 0.006454813, -0.01007169, 0.005861357, -0.001624093, 0.000248981, -2.186536e-05, 1.03779e-06, -2.077386e-08),
    12: (5.100305, -0.05454744, 0.005064694, 0.002301154, -0.0006334468, 7.120251e-05, -4.159176e-06, 1.174186e-07, -7.868575e-10, -1.963666e-11),
    13: (-7.844235, -0.04625892, 0.01349516, -0.00299149, 0.0004695067, -5.173139e-05, 3.864072e-06, -1.846243e-07, 5.083933e-09, -6.141322e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4765, None),  # 1
    (2.0695, 0.7383, 1.544),
    (5.9928, 0.1047, None),
    (6.4562, 0.2816, 1.671),
    (4.0462, 0.4527, None),  # 5
    (18.2168, 0.419, 1.535),
    (18.3422, 0.4113, None),
    (4.3937, 0.3706, 1.639),
    (4.1993, 0.4748, None),
    (-40.645, 0.8411, 1.535),  # 10
    (-1.8906, 0.4764, None),
    (-11.2891, 0.502, 1.535),
    (1.9085, 0.3841, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.8343, None),  # 15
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
