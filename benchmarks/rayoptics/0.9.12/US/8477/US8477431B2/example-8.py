"""Miniature camera lens, 6 elements, 3.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-17.7284, 0.153377, -0.266779, 0.160277, -0.0766802, 0.0467523, -0.0618927),
    2: (-1.10348, -0.0996544, -0.0604644, -0.120108, 0.362502, -0.565162, 0.336529),
    4: (-9.55105, -0.0568883, -0.143334, 0.348944, -1.09438, 1.42113, -0.682936),
    5: (-0.487805, -0.106794, -0.0771688, 0.192865, -0.48439, 0.453593, -0.112916),
    6: (0.219297, -0.152722, -0.062379, 0.313692, -0.586919, 0.358629, 0.0),
    7: (-22.5187, -0.103072, -0.0366512, 0.0614773, -0.125085, 0.0669047, 0.0),
    8: (50.0, -0.138935, 0.0166849, -0.190029, 0.291054, -0.175927, 0.0497893),
    9: (-49.9874, -0.1536, 0.0278532, -0.00171154, 0.00227671, 0.0, 0.0),
    10: (11.4543, 0.00939852, -0.0003044, 0.00589515, -0.00202116, 0.0, 0.0),
    11: (-4.77098, -0.138838, 0.161832, -0.13312, 0.0699015, -0.0146546, 0.000649483),
    12: (0.272309, -0.132517, -0.00403474, 0.00731952, -0.000371759, 0.000117701, -5.79347e-05),
    13: (-3.07676, -0.0962083, 0.0331905, -0.00890297, 0.00150536, -0.000139775, 5.02372e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.14013, 0.325, 1.544),  # 1
    (2.84622, 0.073, None),
    (0.0, 0.176, None),
    (3.3542, 0.51, 1.544),
    (-3.1192, 0.14, None),  # 5
    (-5.066, 0.25, 1.583),
    (8.6887, 0.49, None),
    (-8.1746, 0.325, 1.634),
    (7.6923, 0.12, None),
    (-6.8235, 0.638, 1.53),  # 10
    (-1.36735, 0.081, None),
    (2.81429, 0.886, 1.544),
    (1.17941, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.329, None),  # 15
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
