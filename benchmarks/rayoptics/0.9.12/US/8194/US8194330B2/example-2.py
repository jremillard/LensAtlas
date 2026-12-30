"""Wide-angle lens, 4 elements, 0.817 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.329797, -0.0991022, 0.0080103, -0.000516129, -0.00290769, 0.00144742, 0.00011115, -4.6469e-05, -1.22507e-05, -2.95093e-06, -1.42454e-06, 8.97351e-07, -4.36065e-08, 3.21941e-08, 3.43259e-09, -4.33658e-09, -6.2658e-10, 2.31542e-10),
    4: (-1.0, 0.694438, -0.531319, 0.338394, 0.303425, -0.14396, -0.24557, -0.0381786, 0.0773542, 0.0518796, -0.0128217, 0.0089995, -0.00689953, -0.00438836, -0.00156014, 0.000605106, 0.000303655, 0.000852552, -0.000361327),
    5: (-1.0, 0.295797, -0.342728, 0.353201, 0.0479177, -0.363677, 0.299222, -0.106715, 0.0364952, -0.0274397, 0.00330958, -0.00410909, 0.0046429, 0.00289579, 0.00190571, -0.00255032, 6.50239e-05, -0.000577515, 0.000384689),
    6: (-1.0, -0.000395336, 0.173081, -0.20414, 0.00460573, 0.4123, -0.419193, -0.0190717, -0.217884, 0.255462, 0.550429, -0.312592, -0.16857, -0.0823172, -0.0198524, -0.18425, 0.335844, 0.07923, -0.131083),
    8: (-1.0, 0.0481496, -0.861064, 1.56878, 15.7942, -107.866, 245.302, -227.814, 317.753, -14.8351, -5083.28, 12263.9, -5276.35, -833.757, -25996.5, 28398.7, 39650.6, -73516.7, 30250.7),
    9: (-1.0, 0.113022, -0.936783, 2.86567, -3.76363, 0.92675, 1.32579, 1.30203, -1.22406, -4.82165, 5.93346, -1.29858, -0.0253825, -0.714499, -0.00366189, 0.347034, -0.049596, 0.0026506, -0.0168873),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.4039, 1.4, 1.77621),  # 1
    (4.0197, 2.3446, None),
    (-1.3832, 1.1, 1.5334),
    (11.292, 0.4439, None),
    (2.7871, 1.9166, 1.61965),  # 5
    (-12.0251, 0.378, None),
    (0.0, 0.265, None),
    (-170.219, 1.4993, 1.5334),
    (-0.9804, 2.040902, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
