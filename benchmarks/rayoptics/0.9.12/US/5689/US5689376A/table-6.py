"""Wide-angle lens for a simple camera, 2 elements, 24 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.390483, -0.000177021, -2.2604e-06, -2.49201e-07, 7.30334e-09, 0.0, 0.0),
    2: (-0.7312, 0.000159045, 3.2184e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.00232466, 0.00013031, -0.000157243, 3.44983e-05, -4.18476e-06, 1.50329e-07),
    5: (0.0, -0.000425059, -5.21314e-05, 6.6103e-06, -1.0372e-06, 6.6985e-08, -1.94521e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.19585, 2.015, 1.493777),  # 1
    (9.288639, 1.552, None),
    (0.0, 2.181, None),
    (-5.33792, 2.436, 1.594949),
    (-6.241071, 17.6, None),  # 5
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
out["front_focus"] = None  # this program cannot calculate it
print(json.dumps(out))
