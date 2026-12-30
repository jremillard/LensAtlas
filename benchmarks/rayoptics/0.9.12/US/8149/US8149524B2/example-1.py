"""Wide-angle lens, 16 elements, 24.26 mm, f/3.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.660488, 1.6903e-06, 5.21355e-11, 1.39305e-11, -6.83548e-14, -1.94007e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.146, 3.8, 1.58313),  # 1
    (13.969, 7.22, None),
    (27.17, 1.8, 1.883),
    (16.83, 8.98, None),
    (-56.224, 1.61, 1.497),  # 5
    (33.389, 1.62, None),
    (42.438, 7.8, 1.61601),
    (-23.155, 1.4, 1.88397),
    (-68.614, 5.35, None),
    (163.816, 8.61, 1.796),  # 10
    (-16.58, 1.48, 1.77236),
    (-49.402, 10.99, None),
    (0.0, 0.47, None),
    (22.758, 1.2, 1.78571),
    (15.678, 5.07, 1.67769),  # 15
    (93.75, 0.84, None),
    (66.66, 1.1, 1.883),
    (14.237, 7.73, 1.554),
    (-18.23, 1.0, 1.84175),
    (42.468, 0.49, None),  # 20
    (26.259, 4.67, 1.497),
    (-26.675, 0.15, None),
    (1824.817, 1.2, 1.883),
    (18.568, 7.08, 1.497),
    (-40.152, 0.15, None),  # 25
    (-110.317, 1.79, 1.69895),
    (-51.09, 54.899701, None),  # 27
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
