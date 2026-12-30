"""Infrared lens system that sees a small part of a panorama enlarged, 3 to 5 µm, 1.6 inch F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.913201e-08, 2.099831e-10, -2.360423e-13, 9.930657e-17),
    3: (0.0, -2.538588e-06, 1.911036e-07, -1.079446e-09, 0.0),
    8: (0.0, 2.691147e-06, -1.522851e-09, 1.137695e-12, -3.522315e-16),
    12: (0.0, 4.119103e-06, -4.199662e-09, 2.976186e-12, -8.726252e-16),
    16: (0.0, -2.038376e-05, 8.393839e-08, -3.964191e-10, 4.129972e-13),
    18: (0.0, 1.043506e-06, -9.458699e-09, -1.388398e-11, 2.469938e-13),
    20: (0.0, 6.187808e-06, 3.887525e-09, 1.918247e-10, -1.514982e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (122.055382, 7.62, 2.4332),  # 1
    (304.04816, 109.66323, None),
    (-98.43262, 2.54, 2.252),
    (57.96788, 78.299056, None),
    (-122.156982, 5.08, 2.4332),  # 5
    (-62.113922, 235.224498, None),
    (166.892478, 12.7, 2.4332),
    (-63.664592, 11.227968, None),
    (-97.636838, 2.54, 1.4097),
    (32.991044, 100.282248, None),  # 10
    (113.675414, 12.7, 2.4332),
    (-75.781916, 18.208904, None),
    (-25.50922, 2.54, 1.4097),
    (27.8638, 2.734285, None),
    (-114.555016, 2.54, 2.252),  # 15
    (70.495668, 50.920142, None),
    (34.160714, 5.08, 2.4332),
    (-110.602014, 1.23444, None),
    (-76.712572, 2.54, 2.252),
    (-1206.67018, 5.977306, None),  # 20
    (0.0, 25.4, None),  # 21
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
