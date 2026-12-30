"""Miniature camera lens, 6 elements, 3.08 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.9963, 0.099779, 3.1157, -77.692, 1208.9, -12452.0, 88311.0, -442020.0, 1581900.0, -4056400.0),
    2: (8.6074, -0.020836, -0.94198, 28.618, -553.2, 6921.2, -58847.0, 349990.0, -1479200.0, 4460400.0),
    3: (47.9055, -0.15626, 0.30029, -4.898, 38.286, -196.2, 663.31, -1483.3, 2114.0, -1746.2),
    4: (0.0, 0.11465, -2.9132, -1.5714, 239.45, -2674.2, 17006.0, -71182.0, 204070.0, -403590.0),
    5: (0.0, 0.31566, -0.81913, -47.853, 755.67, -6632.2, 39026.0, -162380.0, 487730.0, -1062800.0),
    6: (90.0, 0.22383, -1.4917, 7.276, -33.163, 110.97, -251.12, 366.58, -315.71, 111.42),
    7: (-91.4186, -0.38922, -0.030527, 2.6452, -11.656, 27.091, -31.31, 10.511, 14.892, -19.333),
    8: (0.0, -0.46731, 0.95543, -5.7465, 33.166, -134.25, 375.39, -739.86, 1042.8, -1052.4),
    9: (0.0, -0.064794, 0.29914, -2.0353, 7.4421, -16.34, 22.479, -19.999, 11.557, -4.1186),
    10: (-1.0, 0.45183, -1.0998, 2.2083, -2.8451, -0.43873, 11.8, -28.428, 38.689, -34.446),
    11: (-49.1749, 0.044535, -0.50346, 0.89828, -0.87491, 0.48302, -0.10948, -0.040416, 0.043365, -0.017583),
    12: (-4.4573, -0.13133, 0.093928, -0.073377, 0.070084, -0.059055, 0.035585, -0.014911, 0.0043946, -0.00091847),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3678, 0.363, 1.55),  # 1
    (2.8182, 0.2625, None),
    (-11.9913, 0.3584, 1.55),
    (-2.9929, 0.04, None),
    (-5.5573, 0.215, 1.68),  # 5
    (-32.5264, 0.0998, None),
    (5.6959, 0.2215, 1.67),
    (3.7041, 0.2909, None),
    (-2.8755, 0.73, 1.55),
    (-0.7559, 0.2282, None),  # 10
    (42.8537, 0.4319, 1.54),
    (0.875, 0.571, None),
    (0.0, 0.2165, 1.52),
    (0.0, 0.3186, None),  # 14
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
