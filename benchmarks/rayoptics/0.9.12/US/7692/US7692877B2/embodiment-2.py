"""Camera lens, 4 elements, 3.23 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.165663, 0.0618343, -0.0172235, 0.0, 0.0),
    5: (1.55208, -0.0221979, -0.0603903, 0.0598651, -0.0294021, 0.00196156),
    6: (-1.0, 0.155053, -0.150117, 0.0904414, -0.0280318, 0.00240685),
    7: (-0.66443, 0.146958, -0.0331116, -0.00800862, 0.0107246, 0.0),
    8: (-10.3907, -0.0817303, 0.0177889, -0.0113993, 0.00359657, -0.000327151),
    9: (-3.74116, -0.0958413, 0.0344796, -0.0116108, 0.00226776, -0.000180733),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.7983, 0.816, 1.729),
    (35.0, 0.302, None),
    (-10.0652, 0.35, 1.583),
    (3.0423, 0.11, None),  # 5
    (100.0, 1.276, 1.544),
    (-1.02122, 0.07, None),
    (1.35002, 0.392, 1.583),
    (0.69964, 0.45, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.4, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.349, None),  # 13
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
