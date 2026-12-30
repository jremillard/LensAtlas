"""Zoom lens, 19 elements, 28.8722 to 101.8262 mm, f/4.1094 to 4.1517. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (3.7447, 17.7933, 6.8854, 37.9586),
    2: (17.1253, 7.6993, 2.3225, 53.3945),
    3: (39.5947, 0.5028, 0.5, 70.5912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.18407e-05, -1.63549e-08, 1.63556e-10, -6.83717e-13, 1.38615e-15),
    14: (0.0, -6.38264e-06, -1.92562e-08, 1.14299e-10, -3.95171e-13, 0.0),
    28: (0.0, -2.15995e-05, -4.6768e-08, 1.32958e-10, -1.32141e-12, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (63.8944, 0.8, 1.92286),  # 1
        (53.299, 5.6825, 1.497),
        (110.1485, 0.2, None),
        (60.6681, 5.3003, 1.59282),
        (161.1727, d5, None),  # 5
        (141.3391, 0.3, 1.5146),
        (92.6708, 1.0, 1.72916),
        (16.7772, 6.4186, None),
        (-54.3686, 0.8, 1.56883),
        (16.8054, 9.0993, 1.64769),  # 10
        (-47.822, 2.0378, None),
        (-19.1205, 0.8, 1.72916),
        (-35.5757, 0.2, 1.5146),
        (-35.5757, d14, None),
        (0.0, 1.0, None),  # 15
        (52.8451, 0.5, 1.92286),
        (36.9595, 7.3993, 1.497),
        (-19.048, 0.8, 1.8042),
        (-56.1874, 0.2, None),
        (218.0432, 1.8427, 1.92286),  # 20
        (-144.3735, d21, None),
        (35.497, 9.3247, 1.59282),
        (-28.6508, 0.8, 2.001),
        (-43.0595, 0.2712, None),
        (30.6853, 2.6206, 1.7725),  # 25
        (14.7798, 5.9929, 1.497),
        (27.6085, 4.2215, None),
        (-83.855, 0.2, 1.5146),
        (-63.8146, 1.0, 1.48749),
        (-117.1399, d30, None),  # 30
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 32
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
print(json.dumps(out))
