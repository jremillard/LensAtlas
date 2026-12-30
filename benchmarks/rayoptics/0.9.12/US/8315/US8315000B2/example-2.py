"""Miniature camera lens, 4 elements, 4.78 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.75899, -0.0266961, -0.00366287, -0.00978487, 0.00382192, 0.0),
    3: (1.32136, -0.00308553, 0.00671917, -0.00267124, -3.0479e-05, 0.0),
    4: (20.0, -0.0277099, 0.0167558, -0.00164903, -0.000532669, 0.0),
    5: (-3.28732, -0.0105208, 0.00589783, 0.000527868, -0.000371589, 0.0),
    6: (-0.754816, 0.029869, -0.0146051, 0.0023935, 0.000355264, 0.0),
    7: (-3.12043, -0.0276708, 0.00277646, -0.000633587, 8.1043e-05, 5.4264e-05),
    8: (-1.74948, -0.0483428, 0.00599966, -0.000602361, 0.000104196, -1.0732e-05),
    9: (-4.7828, -0.0283562, 0.00485224, -0.000770495, 7.1819e-05, -2.974e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (6.808, 1.22, 1.6935),
    (-2.661, 0.1, None),
    (69.793, 0.6, 1.80542),
    (2.975, 0.85, None),  # 5
    (-3.255, 1.19, 1.53175),
    (-1.324, 0.1, None),
    (3.849, 0.88, 1.53175),
    (1.269, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.77, None),  # 11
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
out["bf"] = focus(lens)
print(json.dumps(out))
