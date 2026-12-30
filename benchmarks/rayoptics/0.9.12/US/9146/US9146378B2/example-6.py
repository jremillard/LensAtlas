"""Miniature camera lens, 3 elements, 1.16 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.5816, -0.93307, 0.22485, -21.919, 0.0, 0.0, 0.0),
    2: (-89.231, -3.367, -0.027292, 142.95, 0.0, 0.0, 0.0),
    4: (-2.5357, -5.9941, -11.447, -411.17, 18241.0, -94560.0, 0.0),
    5: (-3.6715, -10.995, 104.33, -1155.6, 9016.6, -22990.0, 0.0),
    6: (-2.1994, -3.7022, 18.609, -55.221, 91.726, -78.819, 27.336),
    7: (-7.2018, -1.2793, 3.6037, -5.4395, 1.5935, 3.2563, -2.2184),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.371, 0.313, 1.544),  # 1
    (-1.589, -0.015, None),
    (0.0, 0.297, None),
    (-0.292, 0.189, 1.544),
    (-0.298, 0.025, None),  # 5
    (0.655, 0.239, 1.544),
    (0.49, 0.25, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.267, None),  # 9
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
