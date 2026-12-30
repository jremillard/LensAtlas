"""Wide-angle lens, 5 elements, 2.07 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (40.456, 0.258, -0.14963, 0.083934, -0.003273, -0.008439, -0.0059767),
    3: (0.27838, 0.4643, 0.13673, -0.62221, 0.99842, 2.9802, -5.4406),
    5: (-43.709, -0.054882, -0.4302, 1.0017, 2.8355, -39.76, 74.05),
    6: (-1.6326, -0.17254, 0.028502, -0.30929, -0.20548, 0.96324, -1.2711),
    7: (17.734, -0.28153, 0.33858, -0.52822, 0.42556, -0.22861, 0.03008),
    8: (-9.5885, -0.079775, 0.13949, -0.14965, 0.071005, -0.0092714, -0.0040156),
    9: (71.18, 0.057809, -0.021854, 0.060269, -0.054681, 0.023103, -0.0037836),
    10: (-2.4791, -0.026402, 0.010691, 0.013077, -0.010371, 0.010164, -0.0027739),
    11: (-32.02, -0.090988, -0.0070804, -0.00029019, 0.0076312, -0.0054486, 0.001071),
    12: (-5.0302, -0.090837, 0.028463, -0.0063725, 0.0007633, -5.6534e-05, 1.843e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.363, 0.344, 1.54),
    (2.002, 0.552, None),
    (0.0, 0.007, None),
    (8.598, 0.811, 1.54),  # 5
    (-1.153, 0.053, None),
    (4.475, 0.311, 1.66),
    (1.778, 0.283, None),
    (-11.472, 0.953, 1.54),
    (-0.978, 0.26, None),  # 10
    (2.169, 0.46, 1.66),
    (0.824, 0.46, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 14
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
