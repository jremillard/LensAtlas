"""Miniature camera lens, 3 elements, 4.501 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.58606, -0.0901823, -0.137, 0.137663, -0.542601),
    3: (-3.97477, -0.257461, 0.153969, -0.336933, 0.206825),
    4: (-3.58007, -0.55881, 0.942463, -1.28626, 0.747407),
    5: (-0.340282, -0.0674981, 0.128926, -0.0603928, 0.0119873),
    6: (-5.58202, -0.0181477, 0.00445479, -0.00017595, -6.9492e-05),
    7: (-0.435223, -0.0330398, -0.00131791, 0.00116762, -0.000139114),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (1.983, 1.25, 1.58913),
    (-1.531, 0.23, None),
    (-0.818, 1.0, 1.81474),
    (-6.455, 0.32, None),  # 5
    (1.388, 1.4, 1.49171),
    (3.852, 1.72, None),  # 7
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
