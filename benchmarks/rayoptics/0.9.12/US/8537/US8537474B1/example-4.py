"""Miniature camera lens, 3 elements, 3.16 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.8517, 0.096082, 0.062655, -1.131, 3.0852, -5.5378, 0.0),
    3: (-1.0, -0.11647, -0.40598, 0.85929, -3.4641, 2.1337, 0.0),
    4: (-1.5418, -0.19539, -0.059598, 2.2186, -10.184, 16.985, -9.8944),
    5: (0.77351, -0.089776, 0.42295, 0.19645, -0.81994, 0.92953, -0.19445),
    6: (-3.8058, -0.39833, 0.28295, -0.10447, -0.0083496, 0.010978, 0.00017882),
    7: (-4.2581, -0.25586, 0.15345, -0.069775, 0.011522, 0.00097546, -0.00062546),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.105, None),  # 1
    (1.17, 0.435, 1.544),
    (30.769, 0.435, None),
    (-1.186, 0.566, 1.65),
    (-2.063, 0.508, None),  # 5
    (1.378, 0.501, 1.53),
    (1.143, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.461, None),  # 9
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
