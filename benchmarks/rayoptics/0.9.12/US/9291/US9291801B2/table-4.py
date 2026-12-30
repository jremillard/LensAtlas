"""Wide-angle lens, 5 elements, 2.79 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.00565, 0.000129),
    2: (0.0, 0.01315, 0.00293),
    3: (0.0, 0.0384, -0.003755),
    4: (0.0, 0.002571, -0.007844),
    5: (0.0, -0.00509, 0.001302),
    6: (0.0, 0.006984, -0.0003398),
    8: (0.0, 0.007993, -0.0002742),
    9: (0.0, 0.04508, -0.004936),
    10: (0.0, 0.07993, -0.004497),
    11: (0.0, 0.04021, 0.004511),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.607, 0.6, 1.535),  # 1
    (17.743, 0.64, None),
    (-181.316, 0.6, 1.535),
    (1.759, 2.152, None),
    (-6.764, 1.174, 1.535),  # 5
    (-2.383, 1.259, None),
    (0.0, 0.466, None),
    (2.631, 1.556, 1.535),
    (-1.886, 0.1, None),
    (-1.632, 0.413, 1.614),  # 10
    (-7.979, 0.7, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.921, None),  # 13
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
