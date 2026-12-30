"""Wide-angle lens, 7 elements, 1.218 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.4222, -0.0087026, 0.000650032, -1.82231e-05, 2.13793e-07, 0.0, 0.0),
    4: (-1.48197, 0.0104214, 0.00928244, -0.00682764, 0.00186458, -0.000237484, 1.25574e-05),
    5: (-0.894273, -0.0220233, -0.00370028, 0.00136952, 2.79431e-05, -1.34352e-05, 3.55677e-23),
    6: (-1.97883, -0.0148007, 0.00102666, -4.69596e-06, 8.27187e-07, 2.89897e-06, 3.55677e-23),
    10: (-252.57, 0.012102, -0.0181396, 0.00599112, -0.000696286, -1.53803e-05, 3.55677e-23),
    11: (-0.570606, 0.124132, -0.0812986, 0.0227015, -0.00266692, 5.60579e-05, 3.55677e-23),
    12: (-0.570606, 0.124132, -0.0812986, 0.0227015, -0.00266692, 5.60579e-05, 3.55677e-23),
    13: (-16.877, -0.0292075, 0.00737949, -0.00102103, 6.71278e-05, 1.31685e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.1332, 0.8, 1.8042),  # 1
    (4.9346, 2.1362, None),
    (3.0381, 0.7, 1.58913),
    (1.1179, 2.5937, None),
    (-3.1901, 1.4971, 1.68893),  # 5
    (-2.4456, 0.8971, None),
    (0.0, 0.3305, None),
    (7.791, 1.8255, 1.618),
    (-3.2705, 0.2044, None),
    (-38.2081, 0.7, 1.68893),  # 10
    (1.8603, 0.005, 1.56732),
    (1.8603, 2.7324, 1.56873),
    (-3.3597, 1.3685, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.125, None),  # 15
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
