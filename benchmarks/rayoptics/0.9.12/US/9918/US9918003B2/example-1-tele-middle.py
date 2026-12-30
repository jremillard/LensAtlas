"""Camera lens, 6 elements, 10.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (3.23218, -0.0003054, 4.53521e-05),
    2: (-90.0, 0.00015913, 5.15981e-05),
    3: (-1.64767, 0.00227739, -6.09668e-06),
    4: (-7.5114, 0.000283658, 7.4196e-05),
    5: (8.775, 0.000190647, 0.000709546),
    6: (7.06211, -0.0012988, 0.000654962),
    8: (-0.769118, -0.00153255, -0.000123634),
    9: (-0.982229, 0.00025172, -0.000195089),
    10: (-4.3931, 0.00205043, -1.72957e-05),
    11: (30.4604, 0.000928199, -0.000181115),
    12: (5.49088, -0.00118023, 3.4333e-05),
    13: (2.34608, -0.00333103, 0.000161864),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.915, 1.3, 1.62041),  # 1
    (69.09, 2.67, None),
    (5.672, 1.4, 1.5924),
    (-7.487, 0.5, None),
    (-9.447, 0.8, 1.80518),  # 5
    (-22.1, 0.1, None),
    (0.0, 0.1, None),
    (3.929, 1.2, 1.64),
    (2.484, 3.48, None),
    (6.037, 1.8, 1.5924),  # 10
    (21.097, 0.5, None),
    (13.374, 1.0, 1.84666),
    (6.94, 3.065559, None),  # 13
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
