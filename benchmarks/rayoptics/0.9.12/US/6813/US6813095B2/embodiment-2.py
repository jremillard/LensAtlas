"""Two-lens phone camera lens. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.38759, 0.02922, 0.02354, -0.035834, 0.032315),
    2: (2.842662, 0.11403, -0.5272025, 2.8131, -6.9866),
    4: (0.0, -0.119044, 0.239381, -0.327872, 1.20281),
    5: (-2.640205, -0.275025, 0.0729738, -0.0355038, -0.0260056),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.54589, 0.75, 1.583),  # 1
    (1.09497, 0.307272, None),
    (0.0, 0.16629, None),
    (-2.38316, 1.375, 1.51633),
    (-0.99183, 2.396941, None),  # 5
    (0.0, 0.625, 1.5168),
    (0.0, 0.625, None),  # 7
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
