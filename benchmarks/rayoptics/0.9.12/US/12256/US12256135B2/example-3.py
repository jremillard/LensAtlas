"""Camera lens, 6 elements, 12.64 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -0.00418307, 0.00149689, -0.000847348, 0.000267501, -3.97751e-05, 2.16051e-06),
    8: (0.0, -0.00216772, 0.000573321, -0.000135772, 2.41817e-05, -1.37987e-06, -9.50059e-09),
    9: (-4.70448, -0.0276003, 0.00561591, -0.00138408, 0.000230576, -2.32076e-05, 9.7959e-07),
    10: (0.0, 0.0012798, 5.55638e-05, -5.37022e-06, 9.26509e-07, -6.95746e-08, 2.53834e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.707, 1.13, 1.618),  # 1
    (9.145, 1.07, None),
    (0.0, 0.88, None),
    (-13.939, 0.4, 1.60342),
    (4.094, 1.49, 1.8515),  # 5
    (-10.702, 0.16, None),
    (-20.317, 0.92, 1.6356),
    (16.176, 2.24, None),
    (-2.684, 1.11, 1.6707),
    (-4.213, 0.07, None),  # 10
    (144.002, 2.21, 1.90366),
    (-15.708, 4.177486, None),  # 12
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
