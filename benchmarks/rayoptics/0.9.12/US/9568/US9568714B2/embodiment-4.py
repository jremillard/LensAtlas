"""Small wide-angle projection lens f/2.8, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.062  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.9657, 0.10906, -0.038592, 0.0077024, 4.1868e-05, -0.00046155, 0.00011588, -1.0222e-05),
    2: (-197.4554, 0.30748, -0.21935, 0.2651, -0.1616, -0.0033563, 0.048965, -0.0149),
    6: (-113.1454, 0.0014424, 0.0026764, -0.0043362, 0.00045128, -0.0019827, 0.0011772, 0.00030526),
    7: (-2.2567, -0.0070733, -0.00094089, 0.002484, -0.0013392, 0.0011284, -0.00077586, 0.00017837),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.1657, 0.4679, 1.5351),  # 1
    (-4.2718, 0.6078, None),
    (0.0, 2.567, 1.5168),
    (0.0, 0.2031, None),
    (0.0, 1.32, None),  # 5
    (7.211, 1.6244, 1.5351),
    (-2.4405, 0.05, None),
    (-64.3842, 0.9, 1.6385),
    (-3.4327, 2.9022, None),  # 9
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
