"""Miniature camera lens, 5 elements, 3.05 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.79695, 0.033627, 2.661, -28.666, 220.52, -1219.4, 4651.8, -11266.0, 15233.0, -8723.3),
    3: (-90.001, 0.46147, -6.3757, 64.603, -483.7, 2297.7, -6676.4, 11286.0, -10122.0, 3893.5),
    4: (-88.695, -0.097977, 2.3722, -34.004, 342.59, -2229.4, 9477.5, -25152.0, 37467.0, -23553.0),
    5: (-1.4209, 0.027893, 6.4268, -92.299, 844.85, -4459.9, 13360.0, -19620.0, 5887.6, 11367.0),
    6: (34.242, -0.23607, -2.9846, 43.531, -334.74, 1288.1, -1154.1, -8779.4, 30865.0, -31359.0),
    7: (9.7207, -0.2986, 0.10031, -1.0045, 10.124, -42.249, 96.736, -115.73, 61.429, -8.8336),
    8: (0.80712, -0.17876, 0.015298, 0.075425, 0.40468, -0.60462, 0.33043, -0.087509, 0.013343, -0.0013635),
    9: (-3.0343, -0.065313, -0.27184, 0.77151, -0.70511, 0.3894, -0.23397, 0.13578, -0.044696, 0.0057215),
    10: (-12.935, -0.23834, 0.26058, -0.096691, -0.019838, 0.035601, -0.016142, 0.0038007, -0.00047358, 2.4735e-05),
    11: (-27.916, -0.096522, -0.0035233, 0.075861, -0.08924, 0.054151, -0.019385, 0.0040881, -0.00046679, 2.2173e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.215, None),  # 1
    (0.88, 0.381, 1.545),
    (2.859, 0.049, None),
    (52.165, 0.202, 1.671),
    (5.48, 0.253, None),  # 5
    (-3.423, 0.207, 1.661),
    (-4.602, 0.303, None),
    (-2.438, 0.587, 1.545),
    (-0.782, 0.191, None),
    (-1.451, 0.366, 1.545),  # 10
    (1.918, 0.449, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3, None),  # 13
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
