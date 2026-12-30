"""Projection lens for a television tube, 84.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.14278, -1.2928e-07, -4.2533e-10, 1.5913e-14, 2.2409e-17),
    2: (3.03468, -2.2978e-07, -5.2783e-10, 1.2357e-13, -2.1059e-17),
    7: (0.0, 3.2759e-07, 4.3299e-10, 4.9903e-13, -3.318e-16),
    8: (12.78419, 1.8182e-06, 2.1562e-10, 1.1299e-12, -4.4354e-16),
    9: (0.3167, -1.7305e-06, 2.516e-09, -1.6231e-12, 5.4321e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.70009, 6.0, 1.4915),  # 1
    (100.57599, 18.79, None),
    (0.0, 17.0, None),
    (71.17807, 23.029, 1.6031),
    (-90.82699, 4.0, 1.7552),  # 5
    (-161.4041, 14.365, None),
    (-960.38209, 7.059, 1.4915),
    (-155.87479, 34.0, None),
    (-46.18203, 3.3, 1.5),
    (-49.0167, 8.0, 1.435),  # 10
    (0.0, 13.0, 1.563),
    (-350.0, 0.0, None),  # 12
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
