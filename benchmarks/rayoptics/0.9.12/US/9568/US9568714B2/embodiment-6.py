"""Small wide-angle projection lens f/2.8, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.081  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.0477, 0.10848, -0.038339, 0.0077327, 3.985e-05, -0.0004619, 0.00011639, -1.0413e-05),
    2: (-94.5295, 0.29025, -0.20858, 0.26705, -0.1621, -0.0032768, 0.049433, -0.014619),
    4: (-371.1687, -0.00076979, 0.0043541, -0.0023774, 0.0014695, -0.0017607, 0.00090937, -0.00022329),
    5: (-1.8237, -0.0073643, 0.00085003, 0.0025492, -0.0015015, 0.0010432, -0.0007988, 0.00017294),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2163, 0.4836, 1.5351),  # 1
    (-3.8848, 2.47, None),
    (0.0, 1.1751, None),
    (17.8461, 0.6024, 1.5351),
    (-2.6404, 0.1, None),  # 5
    (8.779, 1.7821, 1.6385),
    (-5.3074, 2.9945, None),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
