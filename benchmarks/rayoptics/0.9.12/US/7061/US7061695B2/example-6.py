"""Camera lens, 3 elements, 5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1488323, 0.0, 0.0, 0.0, 0.0),
    2: (5.720166, 0.07911972, -0.3086844, 0.8912385, -0.68632905),
    5: (0.0, 0.009450507, 8.5824134e-05, 0.00068959484, 0.00054915085),
    6: (-5.744951, 0.0010169544, -0.00029482389, 7.074586e-05, -2.3252482e-05),
    7: (0.0, 0.004427226, -0.0021136467, 0.00021423077, -2.4599791e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.372571, 1.1998, 1.53),  # 1
    (2.521081, 0.2651, None),
    (0.0, 0.6574, None),
    (-1.180721, 0.8072, 1.59),
    (-1.900876, 0.0979, None),  # 5
    (4.776188, 1.5097, 1.53),
    (-100.073, 0.9695, None),
    (0.0, 0.406, 1.517),
    (0.0, 0.025, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
