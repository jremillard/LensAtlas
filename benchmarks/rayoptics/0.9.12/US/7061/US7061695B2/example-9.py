"""Camera lens, 3 elements, 5.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (19.20642, -0.010243737, -0.009270858, -0.012141643, -0.0047005287, 0.0, 0.0, 0.0),
    6: (0.0, 0.041014658, 0.081738929, -0.31897343, 0.80497156, -0.86008994, 0.30775966, 0.0),
    7: (0.0, 0.064314342, -0.0053249786, 0.037429655, -0.019403391, 0.003905023, 3.341013e-05, 0.0),
    10: (0.0, -0.018420485, 0.0014508599, -0.00017794895, 7.0228893e-06, 2.0077432e-08, 5.6230036e-09, 5.99365e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (1.6628, 1.159, 1.53),
    (5.72, 0.153, None),
    (0.0, 0.076, None),
    (0.0, 0.728, None),  # 5
    (-1.1197, 0.698, 1.583),
    (-1.61415, -0.316, None),
    (0.0, 0.401, None),
    (8.13254, 1.765, 1.53),
    (9.83558, 1.273, None),  # 10
    (0.0, 0.3, 1.523),
    (0.0, 0.025, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
