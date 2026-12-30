"""Zoom lens, 5 elements, 7.51 to 21.62 mm, f/3.71 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9
    1: (16.38, 8.43),
    2: (5.92, 11.84),
    3: (1.0, 16.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000630733, 8.047e-05, -2.41468e-06, 2.49221e-08),
    3: (0.0, -0.000901978, 0.000135944, -4.48134e-06, 5.17594e-08),
    5: (-7.388, 0.00377081, -6.67603e-05, -2.2417e-05, 2.92987e-06),
    8: (-100.0, 0.00287287, 0.00039001, -9.58675e-05, 1.09405e-05),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-18.595, 0.7, 1.755),  # 1
        (13.016, 1.03, 1.63494),
        (100.0, d3, None),
        (0.0, -0.4, None),
        (6.133, 2.0, 1.8061),  # 5
        (-8.787, 0.7, 1.84666),
        (18.518, 2.1, 1.497),
        (25.852, 0.74, None),
        (0.0, d9, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.42, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
print(json.dumps(out))
