"""Camera lens, 6 elements, 23.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (2.11038, 0.00015247, 1.9472e-06, -4.1778e-08, 3.3666e-10, 0.0),
    11: (-0.2896, 5.8047e-05, 3.621e-07, -3.9256e-09, 9.6925e-11, -3.7963e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.243, 1.0, 1.6889),  # 1
    (28.177, 0.89, None),
    (20.469, 2.96, 1.83481),
    (-16.646, 0.1, None),
    (0.0, 4.41, None),  # 5
    (-19.793, 1.46, 1.883),
    (-13.437, 3.41, None),
    (-9.843, 1.0, 1.9229),
    (-22.245, 0.1, None),
    (-109.555, 3.38, 1.8514),  # 10
    (-10.743, 2.56, None),
    (-16.519, 1.0, 1.5955),
    (67.7848, 12.52, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.493313, None),  # 15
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
