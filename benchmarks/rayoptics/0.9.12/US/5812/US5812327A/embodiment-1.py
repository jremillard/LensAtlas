"""Camera lens, 3 elements, 3.89 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.27284, -0.014602, 0.018137, -0.0050404, -0.0018991),
    4: (-10.373, -0.006192, 0.0038074, -0.00034704, -7.1533e-05),
    5: (-0.43765, -3.8381e-05, 0.0050146, -0.0016226, 0.00023966),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.618, 3.65, 1.583),  # 1
    (1.656, 1.4, None),
    (0.0, 0.8, None),
    (4.889, 2.15, 1.491),
    (-2.105, 4.4, None),  # 5
    (0.0, 0.55, 1.52),
    (0.0, 1.231834, None),  # 7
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
