"""Infrared panorama camera with a convex mirror, 3 to 5 µm, 360 degrees around, F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.023  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.8709, 4.582883e-08, 5.760348e-12, 8.034235e-18, -3.226895e-20),
    3: (0.0, -2.691147e-06, 1.522851e-09, -1.137695e-12, 3.522315e-16),
    7: (0.0, -4.119103e-06, 4.199662e-09, -2.976186e-12, 8.726252e-16),
    11: (0.0, 2.038376e-05, -8.393839e-08, 3.964191e-10, -4.129972e-13),
    13: (0.0, -1.043506e-06, 9.458699e-09, 1.388398e-11, -2.469938e-13),
    15: (0.0, -6.187808e-06, -3.887525e-09, -1.918247e-10, 1.514982e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.381691, -198.037704, "mirror"),  # 1
    (-166.892478, -12.7, 2.4332),
    (63.664592, -11.227968, None),
    (97.636838, -2.54, 1.4097),
    (-32.991044, -100.282248, None),  # 5
    (-113.675414, -12.7, 2.4332),
    (75.781916, -18.208904, None),
    (25.50922, -2.54, 1.4097),
    (-27.8638, -2.734285, None),
    (114.555016, -2.54, 2.252),  # 10
    (-70.495668, -50.920142, None),
    (-34.160714, -5.08, 2.4332),
    (110.602014, -1.23444, None),
    (76.712572, -2.54, 2.252),
    (1206.67018, -5.977306, None),  # 15
    (0.0, -25.4, None),  # 16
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
