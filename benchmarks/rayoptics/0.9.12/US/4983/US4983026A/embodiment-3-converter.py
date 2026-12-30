"""Camera lens, 7 elements, 58.5 mm, f/4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.3431e-05, 1.0377e-06, -5.3948e-08, 1.0882e-09),
    10: (0.0, 6.0595e-05, 5.3672e-09, 1.8969e-08, 4.9203e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.23, 4.12, 1.78831),  # 1
    (35.36, 1.25, None),
    (-51.07, 2.1, 1.584),
    (15.22, 2.14, None),
    (-29.3, 2.34, 1.4914),  # 5
    (-14.98, 0.33, None),
    (14.62, 2.22, 1.4914),
    (31.78, 2.0, None),
    (0.0, 1.4, None),
    (-100.0, 1.72, 1.584),  # 10
    (-22.0, 2.54, None),
    (-11.35, 0.8, 1.805),
    (-89.79, 0.17, None),
    (-132.01, 2.52, 1.54072),
    (-20.17, 32.429, None),  # 15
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
out["bf"] = focus(lens)
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
