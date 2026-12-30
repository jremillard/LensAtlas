"""Zoom lens, 24 elements, 20 to 80 mm, f/3.49 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d25, d30
    1: (0.9, 29.74, 15.38),
    2: (23.99, 20.73, 1.3),
    3: (36.0, 1.91, 8.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.89702e-07, 2.32971e-10, -1.16421e-13, 7.10643e-17, -1.3643e-20),
}  # fmt: skip


def rows(d18, d25, d30):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (95.37749, 2.85, 1.772499),  # 1
        (35.58322, 21.12332, None),
        (-135.55338, 2.0, 1.603001),
        (86.76814, 7.91957, None),
        (77.77528, 5.06125, 1.92286),  # 5
        (178.75533, 3.55444, None),
        (307.0521, 8.69965, 1.48749),
        (-87.42857, 2.0, 1.603001),
        (-106.94506, 9.83103, None),
        (122.87201, 5.66234, 1.522494),  # 10
        (-630.82928, 0.2, None),
        (-945.44474, 2.0, 1.85478),
        (49.13627, 11.6595, 1.496999),
        (-182.04012, 0.2, None),
        (143.91871, 5.5, 1.522494),  # 15
        (-278.41578, 0.2, None),
        (90.69667, 6.85513, 1.772499),
        (-215.7482, d18, None),
        (-668.92717, 1.2, 1.58913),
        (25.85428, 3.81622, None),  # 20
        (-94.64299, 1.2, 1.51633),
        (22.27025, 3.79165, 1.755199),
        (199.79852, 2.20808, None),
        (-36.14348, 1.2, 1.58913),
        (121.4155, d25, None),  # 25
        (101.78909, 3.31668, 1.58913),
        (-51.98522, 0.2, None),
        (70.23678, 4.07065, 1.496999),
        (-36.15321, 1.4, 1.834),
        (742.15054, d30, None),  # 30
        (0.0, 16.62219, None),
        (47.45502, 6.79705, 1.496999),
        (-55.09592, 1.99705, None),
        (-70.45188, 3.85892, 1.92286),
        (-32.00287, 1.2, 1.90366),  # 35
        (-241.42356, 19.7063, None),
        (-66.18822, 5.23555, 1.51633),
        (-57.17387, 3.00014, None),
        (161.97187, 6.34333, 1.496999),
        (-25.51947, 1.2, 2.001),  # 40
        (-64.17764, 0.19825, None),
        (58.74862, 2.72778, 1.496999),
        (154.59405, 43.74, None),  # 43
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
