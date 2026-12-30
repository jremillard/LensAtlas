"""Camera lens, 4 elements, 1 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00056, 0.42858, -0.67453, 1.8195, -1.2588),
    4: (0.00456, 0.51631, -1.098, 3.5182, -2.9146),
    7: (0.00038, -0.47005, 4.841, -2.0694, -6.8707),
    8: (-0.28435, 0.37555, 1.4637, -3.6114, 16.012),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.891, 0.1566, 1.49583),  # 1
    (1.0823, 0.3564, None),
    (3.2472, 0.6713, 1.7433),
    (-1.3549, 0.6943, None),
    (-2.0177, 0.1343, 1.9229),  # 5
    (-26.4449, 0.0336, None),
    (9.5207, 0.7381, 1.497),
    (-0.5805, 1.074, None),
    (0.0, 0.2909, 1.5168),
    (0.0, 1e-05, None),  # 10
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
