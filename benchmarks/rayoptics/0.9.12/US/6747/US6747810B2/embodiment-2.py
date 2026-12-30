"""Camera lens, 4 elements, 6.39 mm, f/4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-5.9579, -0.0072378, 0.018082, -0.0035411, -0.00094281, -0.00060949, 0.00035637, -5.0158e-06, -1.3664e-05),
    7: (-2.6651, -0.012304, 0.017313, -0.003442, -0.0018666, -0.0007682, 0.00099373, -0.00028723, 2.7178e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.6108, 1.7, 1.84666),  # 1
    (-13.6108, 1.3, None),
    (-3.0178, 0.6, 1.92286),
    (24.2458, 3.7, 1.816),
    (-3.6787, 0.25, None),  # 5
    (3.85, 1.5, 1.4902),
    (4.25, 4.225, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.000136, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
