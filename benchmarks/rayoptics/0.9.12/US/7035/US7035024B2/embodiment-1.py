"""Camera lens, 3 elements, 4.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.862382, 0.0078392, -0.19869, 0.34182, -0.17043),
    5: (-1.40173, -0.0023979, 0.0069879, 0.00083591, 0.0028728),
    6: (-2.749003, -0.055564, 0.014401, -0.0049223, 0.00084089),
    7: (-0.8341986, -0.03113, -0.0023049, 0.00057665, -3.4849e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (1.893, 1.12, 1.48749),
    (-4.187, 0.41, None),
    (-0.981, 1.17, 1.50914),
    (-2.397, 0.13, None),  # 5
    (2.114, 1.5, 1.50914),
    (3.019, 0.45, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.3675757, None),  # 11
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
