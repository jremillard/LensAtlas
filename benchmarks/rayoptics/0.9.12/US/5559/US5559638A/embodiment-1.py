"""Camera lens, 12 elements, 28.25 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 1.8334e-05, 3.0606e-08, -5.2166e-11, 1.6944e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.5408, 2.0821, 1.816),  # 1
    (19.4886, 7.9789, None),
    (86.1171, 3.501, 1.80518),
    (-200.9591, 1.593, None),
    (155.5767, 1.8176, 1.56873),  # 5
    (20.4973, 7.7971, None),
    (-33.5471, 1.8701, 1.62588),
    (-56.9362, 0.15, None),
    (32.1955, 8.0695, 1.816),
    (-24.1592, 1.7181, 1.7552),  # 10
    (-53.6837, 3.9586, None),
    (29.0462, 2.6241, 1.6727),
    (25.0542, 3.0923, None),
    (0.0, 4.496, None),
    (-15.7567, 1.7821, 1.7552),  # 15
    (-21.3887, 0.15, None),
    (-48.3373, 1.9426, 1.80518),
    (-170.0088, 0.5972, None),
    (-395.7774, 2.8447, 1.6779),
    (-33.8506, 0.749, None),  # 20
    (-60.2366, 5.3706, 1.7725),
    (-17.5236, 1.6794, 1.7552),
    (-25.788, 37.0125, None),  # 23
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
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
