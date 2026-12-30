"""Small wide-angle lens, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.15839176, -0.029458494, 0.012399661, -0.0045136915),
    4: (0.0, 0.085044469, 0.7590092, -0.99410758, 0.82857573),
    8: (0.0, -0.18103517, 0.01886528, 0.20580995, -0.28019987),
    9: (0.0, 0.10839222, -0.22289569, 0.26052088, -0.082524062),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.64395, 0.51884, 1.72916),  # 1
    (2.39118, 1.60459, None),
    (-4.56561, 0.51884, 1.53048),
    (4.04117, 0.89532, None),
    (-10.76378, 0.92015, 1.7859),  # 5
    (-1.72484, 0.43796, None),
    (0.0, 0.94098, None),
    (-4.88805, 0.97305, 1.53048),
    (-1.19585, 0.74917, None),
    (0.0, 0.79123, 1.546),  # 10
    (0.0, 0.19456, 1.5255),
    (0.0, 0.5381661, None),  # 12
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
