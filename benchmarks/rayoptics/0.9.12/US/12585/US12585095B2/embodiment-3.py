"""Small fast projection lens f/1.1, 4.6 mm, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.7324, -0.001259, 0.002919, -0.001905, 0.0004359, -4.51e-05, 0.0),
    2: (-4.761, -0.004363, 0.00113, -0.001129, 0.0002267, -1.936e-05, 0.0),
    3: (-0.8857, 0.06407, -0.01779, 0.02476, -0.008444, 0.0009533, 0.0),
    4: (-2.519, -0.06779, 0.02771, 0.002484, -0.0003883, -0.000404, 7.779e-05),
    5: (0.8146, -0.0228, 0.006046, -0.001953, 0.0003601, -4.354e-05, 2.249e-06),
    6: (0.003757, -0.03567, 0.01119, -0.002848, 0.0003973, -3.128e-05, 1.061e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.124, 1.312, 1.545),  # 1
    (124.096, 1.93, None),
    (-1.061, 0.381, 1.636),
    (-1.15, 0.065, None),
    (3.82, 1.554, 1.636),  # 5
    (4.805, 0.858, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
