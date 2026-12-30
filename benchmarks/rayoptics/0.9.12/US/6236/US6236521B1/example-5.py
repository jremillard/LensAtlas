"""Digital still camera lens, 5 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.018986, -0.0029731, 0.000260021),
    3: (0.0, 0.00512444, -0.0159078, -0.0971925),
    9: (0.0, -0.0718366, 0.0184468, -0.00598903),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.74, 0.33, 1.772499),  # 1
    (1.338, 2.33, None),
    (1.161, 0.6, 1.567322),
    (-4.006, 0.33, None),
    (0.0, 0.33, None),  # 5
    (-0.747, 0.23, 1.84666),
    (2.537, 0.83, 1.696797),
    (-1.207, 0.07, None),
    (1.832, 0.8, 1.563839),
    (-3.531, 0.17, None),  # 10
    (0.0, 1.13, 1.51633),
    (0.0, 0.42, None),  # 12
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
