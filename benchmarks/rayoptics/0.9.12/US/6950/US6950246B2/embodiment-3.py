"""Phone camera lens, 4 elements, 4.7 mm, f/2.08, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.37539, 0.012801, 0.0068695, 0.0),
    2: (15.098, -0.003294, -0.025345, 0.0),
    4: (1.3544, -0.021703, -0.0063127, -0.0081155),
    5: (-1.2296, -0.0033113, -0.011439, 0.0),
    6: (1.966, 0.0093712, 0.0027884, 0.0),
    7: (-4.0965, -0.030803, 0.0057752, 0.0),
    8: (0.0, -0.0017624, 0.00015002, 0.0),
    9: (-9.6398, -0.0094524, 7.8945e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9, 1.22, 1.5091),  # 1
    (5.28, 0.1, None),
    (0.0, 0.63, None),
    (-1.51, 1.18, 1.5091),
    (-1.49, 0.05, None),  # 5
    (-4.39, 1.46, 1.5091),
    (-1.13, 0.1, None),
    (0.0, 0.5, 1.5839),
    (1.42, 0.44, None),
    (0.0, 1.32, None),  # 10
    (0.0, 0.04513275, None),  # 11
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
out["image"] = focus(lens)
print(json.dumps(out))
