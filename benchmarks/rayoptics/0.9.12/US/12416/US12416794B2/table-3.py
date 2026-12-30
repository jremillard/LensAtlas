"""Camera lens, 13 elements, 87.8766 to 25.9505 mm, f/2.9 to 8.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d11, d18, d21
    1: (1e10, 1.5, 21.0666, 2.2, 12.7945),
    2: (63.418, 8.9551, 13.6116, 11.9944, 3.0),
    3: (27.465, 18.0666, 4.5, 21.106, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.99576e-06, -7.78596e-10, -1.67883e-12, 5.30277e-15),
    9: (0.0, 5.38841e-06, -2.33885e-09, 2.70945e-12, 2.47653e-15),
}  # fmt: skip


def rows(d9, d11, d18, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (98.164, 3.8639, 1.92286),  # 1
        (-784.3577, 1.0, 1.497),
        (27.5834, 17.1841, None),
        (163.4552, 6.9948, 1.497),
        (-33.5015, 0.9133, None),  # 5
        (-29.4497, 1.0, 1.84666),
        (-57.3774, 0.2, None),
        (49.1121, 9.1606, 1.59282),
        (-35.5559, d9, None),
        (-85.4429, 0.8, 1.5556),  # 10
        (36.4897, d11, None),
        (0.0, 1.0, None),
        (90.9642, 0.8, 1.84666),
        (32.0307, 3.2946, None),
        (266.9782, 3.7448, 1.82748),  # 15
        (-54.3529, 0.2, None),
        (28.2447, 7.5604, 1.437),
        (-41.2961, d18, None),
        (463.2052, 2.2, 1.84666),
        (-53.034, 0.8, 1.77899),  # 20
        (22.5173, d21, None),
        (47.1906, 5.6024, 1.57279),
        (-29.6587, 2.2428, None),
        (-29.5772, 1.0, 1.56133),
        (39.5661, 34.3772, None),  # 25
        (0.0, 2.5, 1.51633),
        (0.0, 1.0, None),  # 27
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
