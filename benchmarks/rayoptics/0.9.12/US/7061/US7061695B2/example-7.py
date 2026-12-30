"""Camera lens, 3 elements, 5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (19.20642, -0.010243737, -0.009270858, -0.012141643, -0.0047005287, 0.0, 0.0),
    4: (0.0, 0.044252743, 0.068139433, 0.024501737, -0.059331288, 0.00035363612, 0.035807664),
    5: (0.0, 0.05961281, 0.016783025, 0.01574746, -0.0030817803, -0.003108184, 0.0015326313),
    7: (0.0, -0.018042455, 0.0014764062, -0.0001763396, 7.0521326e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6628, 1.159, 1.53),  # 1
    (5.72, 0.2, None),
    (0.0, 0.757, None),
    (-1.07837, 0.698, 1.59),
    (-1.54155, 0.085, None),  # 5
    (8.13254, 1.672, 1.53),
    (13.63016, 1.27, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.025, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
