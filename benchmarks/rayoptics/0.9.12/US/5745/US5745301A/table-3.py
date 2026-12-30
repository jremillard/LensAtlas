"""Small zoom lens for an electronic camera, 3.81-7 mm, F/2.6-2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d2, d4, d7
    1: (6.595, 0.0, 3.42291),
    2: (4.885, 1.093, 4.00483),
    3: (3.163, 1.69, 5.12847),
    4: (2.763, 1.63, 5.58981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.7828e-05, 1.1677e-05, -8.8761e-08, -1.3523e-08, 4.3159e-10, 0.0),
    4: (-1.0, 0.010506, -0.00086755, 0.0013016, 0.00033806, -0.00038492, 8.8656e-05),
    5: (0.0, 0.00031087, -0.00034019, 0.00053088, 2.4463e-05, -0.00013487, 3.6458e-05),
    7: (0.0, 0.010152, 0.00044352, 0.0003207, 0.00016785, 2.4794e-05, -1.1762e-05),
}  # fmt: skip


def rows(d2, d4, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (16.9962, 2.50844, 1.59142),  # 1
        (3.1866, d2, None),
        (2.8898, 3.21633, 1.48914),
        (7.1808, d4, None),
        (3.2207, 1.14834, 1.59142),  # 5
        (-3.7108, 1.44272, 1.59495),
        (6.505, d7, None),  # 7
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
