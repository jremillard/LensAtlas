"""Camera lens, 3 elements, 3.382 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-50.0, 0.019628, 0.0042261, -0.0014046, 0.00024571),
    2: (-7.1499, 0.0463, 0.0058156, -0.0055287, 0.0025143),
    4: (-2.0, -0.036178, -0.035359, 0.033661, -0.076906),
    5: (-2.0, 0.0088131, -0.10394, 0.066365, -0.021004),
    6: (-2.9193, -0.051842, 0.00075512, 0.0023514, -0.0021619),
    7: (-5.5157, -0.044404, 0.019663, -0.0073281, 0.00092529),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.748, 0.756, 1.53048),  # 1
    (-6.165, 0.933, None),
    (0.0, 0.5, None),
    (-12.672, 1.734, 1.48749),
    (-0.898, 0.1, None),  # 5
    (5.623, 0.7, 1.5834),
    (1.145, 1.3, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.5357336, None),  # 9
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
