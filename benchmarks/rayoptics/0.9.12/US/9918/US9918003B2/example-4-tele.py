"""Camera lens, 6 elements, 15 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-19.2634, -0.000282433, 3.81416e-06),
    2: (90.0, 0.000323423, 2.68125e-06),
    3: (-0.8608, 0.00263313, 4.15438e-05),
    4: (-28.6471, 0.000810119, 2.03306e-06),
    5: (9.11794, 0.00504006, 0.000254023),
    6: (73.8599, 0.00281749, 0.000563571),
    8: (-0.857667, -0.00365406, -0.000484007),
    9: (-0.226017, -0.00368837, -0.00137027),
    10: (16.5894, 0.00255538, 1.45887e-05),
    11: (9.21247, 0.000290663, -7.09973e-06),
    12: (-7.20764, -0.00110889, -5.90829e-05),
    13: (8.94495, -0.00328402, -4.17715e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.268, 1.3, 1.62041),  # 1
    (-51.647, 3.16, None),
    (5.7, 1.4, 1.5924),
    (-12.8, 0.6, None),
    (-9.999, 0.8, 1.80518),  # 5
    (191.283, 0.1, None),
    (0.0, 0.1, None),
    (5.214, 1.2, 1.64),
    (2.487, 2.94, None),
    (18.649, 1.8, 1.5924),  # 10
    (26.555, 0.5, None),
    (8.399, 1.0, 1.84666),
    (11.838, 2.864331, None),  # 13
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
