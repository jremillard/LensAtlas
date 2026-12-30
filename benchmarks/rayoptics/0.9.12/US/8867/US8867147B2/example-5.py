"""Wide-angle lens, 10 elements, 20.2 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5241, -1.10225e-05, -2.84986e-09, -8.83468e-11, -3.30023e-14),
    4: (-1.2716, 2.31803e-05, 3.75925e-09, 2.32637e-10, -3.37989e-13),
    5: (-1.2538, 3.04922e-07, 3.27983e-09, -2.2526e-11, 2.77982e-14),
    17: (-10.7414, 4.25887e-06, 1.37568e-08, 2.57088e-11, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.4, 2.0, 1.6779),  # 1
    (14.7, 8.8, None),
    (40.93, 1.5, 1.741),
    (31.487, 9.55, None),
    (-44.271, 2.0, 1.49782),  # 5
    (34.432, 15.0, 1.8044),
    (-144.886, 12.46, None),
    (0.0, 6.42, None),
    (119.763, 8.74, 1.49782),
    (-28.514, 1.0, 1.7728),  # 10
    (-70.685, 0.99, None),
    (34.375, 10.24, 1.49782),
    (-87.851, 4.21, None),
    (69.68, 5.54, 1.49782),
    (-78.466, 1.39, 1.8061),  # 15
    (23.736, 9.6, 1.58913),
    (-52.519, 39.088257, None),  # 17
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
