"""Miniature camera lens, 6 elements, 5.99 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2977, 0.013055, -0.032943, 0.14496, -0.32166, 0.43682, -0.36465, 0.18254, -0.049986, 0.0056786),
    2: (19.9588, -0.020428, 0.21821, -0.6007, 1.1218, -1.4405, 1.206, -0.62481, 0.1822, -0.022895),
    3: (-48.3042, -0.11219, 0.48105, -1.2171, 2.2205, -2.8851, 2.538, -1.4139, 0.44868, -0.061624),
    4: (-76.1461, 0.031267, 0.079267, -0.44627, 1.2374, -2.2387, 2.5498, -1.7323, 0.63509, -0.096775),
    5: (-12.0244, -0.081451, -0.0843, 0.88626, -4.0887, 7.1463, -4.2391, -4.2379, 7.529, -3.0982),
    6: (-62.1679, -0.47474, 2.006, -4.9675, 7.196, -6.5286, 5.0044, -5.4772, 4.7663, -1.6401),
    7: (-45.7201, -0.35408, 0.72764, 1.263, -12.855, 38.809, -62.134, 55.947, -26.816, 5.3462),
    8: (-11.8646, -0.25215, 0.49666, -0.76719, 1.0381, -0.66055, 0.017848, 0.098127, 0.031389, -0.028465),
    9: (0.0, -0.0080912, -0.006792, -0.021736, 0.049312, -0.020538, -0.0064199, 0.007223, -0.0020015, 0.00018924),
    10: (0.0, 0.0072025, 0.014388, -0.072278, 0.10353, -0.081075, 0.03871, -0.011304, 0.0018531, -0.00013019),
    11: (60.5913, -0.072409, 0.072369, -0.054504, 0.02905, -0.0098617, 0.0019088, -0.00019194, 9.5762e-06, -3.0055e-07),
    12: (0.0, -0.11944, 0.10355, -0.08958, 0.0574, -0.025398, 0.0075112, -0.001418, 0.00015295, -7.0451e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5245, 1.0626, 1.55),  # 1
    (-20.496, 0.114, None),
    (-13.0677, 0.24, 1.67),
    (3.9204, 0.5986, None),
    (-5.4228, 0.2872, 1.67),  # 5
    (-2.5107, 0.0595, None),
    (-4.0968, 0.2479, 1.55),
    (6.8412, 0.6935, None),
    (-7.7843, 0.3, 1.55),
    (-82.8259, 0.6, None),  # 10
    (-19.9399, 0.5411, 1.64),
    (22.2627, 0.0519, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5337, None),  # 14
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
