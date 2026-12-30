"""Wide-angle lens, 3 elements, 0.565 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.82995, 1.95941, -9.41015, 12.2664, -10.3796, 25.058, -19.9537),
    4: (-2.78973, 7.70474, -70.535, 641.973, -4323.91, 14915.6, -19647.0),
    7: (-44.3879, 3.13426, -41.0059, 338.398, -1580.08, 3733.65, -3539.36),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.24, 1.5168),  # 1
    (0.0, 0.176, 1.5229),
    (0.2457, 0.341, None),
    (0.2957, 0.418, 1.5229),
    (0.0, 0.3, 1.5168),  # 5
    (0.0, 0.122, None),
    (0.7245, 0.135, 1.5229),
    (0.0, 0.3, 1.5168),
    (0.0, 0.553, 1.5168),
    (0.0, 0.02, None),  # 10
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
