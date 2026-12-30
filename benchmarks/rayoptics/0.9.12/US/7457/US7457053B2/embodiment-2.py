"""Camera lens, 4 elements, 2.019 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.163162, -0.15643, 0.519699, -1.63154),
    5: (-70.1805, 0.223508, -0.11752, 2.258403),
    6: (-35.9372, -0.01905, -1.59915, 0.904728),
    9: (-4.27854, -0.18522, -0.23443, 0.056815),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.8493, 0.25, 1.4431),
    (0.0, 0.6, 1.474),
    (0.0, 0.0789, 1.4821),
    (2.281, 0.3036, None),  # 5
    (1.3276, 0.0894, 1.4431),
    (0.0, 0.4, 1.474),
    (0.0, 0.1458, 1.4431),
    (1.9554, 0.633, None),  # 9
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
