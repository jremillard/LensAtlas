"""Camera lens, 6 elements, 3.366 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (-21.765, 0.00041269, -0.00064982, 0.00038697, -0.00016369, 4.4967e-05, -8.0175e-06, 9.0025e-07, -5.7812e-08, 1.6125e-09),
    12: (-13.188, 0.00095827, -0.0013082, 0.00086609, -0.00034481, 8.7325e-05, -1.4157e-05, 1.4261e-06, -8.1277e-08, 1.9995e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.278, 1.2, 1.6968),  # 1
    (3.212, 4.052, None),
    (-5.165, 2.462, 1.8348),
    (-7.509, 0.09, None),
    (6.644, 2.188, 1.6477),  # 5
    (-23.524, 1.031, None),
    (6.525, 1.912, 1.6204),
    (-6.525, 0.0, None),
    (-6.525, 0.6, 1.9525),
    (12.58, 0.42, None),  # 10
    (13.092, 1.295, 1.8017),
    (-11.236, 1.0, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.6, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 3.352, None),  # 16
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
