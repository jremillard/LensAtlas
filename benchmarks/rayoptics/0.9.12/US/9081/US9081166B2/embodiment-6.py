"""Camera lens, 9 elements, 1 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 1.61902, -0.336504, 90.6181),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.5651, 0.1269, 1.83481),  # 1
    (3.1783, 0.0024, None),
    (0.5337, 0.0391, 2.00272),
    (0.6402, 0.0447, None),
    (1.8063, 0.0242, 1.84666),  # 5
    (0.3201, 0.1009, 1.525),
    (1.308, 0.0502, None),
    (0.0, 0.0242, None),
    (1.5818, 0.0145, 1.56732),
    (0.3989, 0.2505, None),  # 10
    (0.5618, 0.0527, 1.8042),
    (-2.3773, 0.0218, None),
    (-8.6592, 0.0145, 1.69895),
    (0.5301, 0.0667, None),
    (0.8749, 0.0714, 2.001),  # 15
    (-0.7653, 0.0321, None),
    (-0.5793, 0.0145, 1.72825),
    (1.6181, 0.285104, None),  # 18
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
