"""Miniature camera lens, 5 elements, 1.46 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.1567, -0.77668, 57.246, -4193.2, 165960.0, -4095400.0, 63243000.0, -595350000.0, 3124600000.0, -7011500000.0),
    2: (1.3279, -16.529, 262.73, -7546.4, 181560.0, -2441100.0, 6736000.0, 258230000.0, -3304300000.0, 12559000000.0),
    3: (-9.995, -8.6968, 349.82, -27456.0, 1365200.0, -42772000.0, 848190000.0, -10335000000.0, 70600000000.0, -206970000000.0),
    4: (19.7517, -1.1485, -158.51, 17598.0, -1172500.0, 48234000.0, -1227700000.0, 18891000000.0, -161010000000.0, 584240000000.0),
    6: (-0.3154, 5.2164, 684.4, -79602.0, 6185400.0, -296790000.0, 8884000000.0, -161430000000.0, 1628500000000.0, -6994700000000.0),
    7: (-18.1635, -23.209, 879.65, -24379.0, 520020.0, -7712400.0, 75568000.0, -461100000.0, 1570000000.0, -2252600000.0),
    8: (63.0999, -4.443, 127.81, -2859.5, 49226.0, -579590.0, 4327400.0, -19258000.0, 45877000.0, -44077000.0),
    9: (-99.0, 1.6893, -59.991, 888.56, -6809.7, 31093.0, -88649.0, 152850.0, -137060.0, 35574.0),
    10: (-17.514, 1.9527, -66.96, 867.08, -6409.5, 31288.0, -102980.0, 215880.0, -252250.0, 118260.0),
    11: (85.832, -1.0756, -4.4745, 71.193, -563.43, 3009.4, -11171.0, 27540.0, -40092.0, 25934.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8543, 0.21, 1.54),  # 1
    (0.8247, 0.025, None),
    (0.5385, 0.2614, 1.54),
    (-1.2688, 0.025, None),
    (0.0, 0.1829, None),  # 5
    (-0.2545, 0.2311, 1.67),
    (-0.4506, 0.025, None),
    (-4.7099, 0.213, 1.67),
    (-3.1092, 0.0377, None),
    (-3.2573, 0.21, 1.63),  # 10
    (-5.8455, 2.3087, None),  # 11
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
