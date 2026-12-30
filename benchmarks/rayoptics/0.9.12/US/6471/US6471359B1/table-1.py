"""Wide projection lens for a flat television, 11.499 mm, field 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.58  # no value depends on it
DISTANCE = 540.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.218449, 9.3441e-07, 1.25542e-09, -9.54133e-13, 2.1207e-16),
    2: (0.053179, -8.4925e-07, 3.63847e-09, -2.16156e-12, -2.96822e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (78.70784, 5.0, 1.492),  # 1
    (37.29446, 23.7, None),
    (125.68927, 5.0, 1.755199),
    (31.48412, 12.421938, None),
    (-160.0, 5.0, 1.563839),  # 5
    (160.0, 6.519286, None),
    (-61.01801, 13.0, 1.60342),
    (-29.34008, 4.0, 1.744002),
    (-63.37559, 11.0, None),
    (364.63158, 12.384505, 1.60342),  # 10
    (-98.4377, 129.631359, None),
    (0.0, 19.1, None),
    (850.0, 3.0, 1.716998),
    (23.92095, 10.0, 1.755199),
    (-179.78647, 8.8, None),  # 15
    (126.51535, 13.0, 1.487489),
    (-28.07726, 2.2, 1.755198),
    (42.15786, 11.0, 1.487489),
    (-73.89607, 1.0, None),
    (71.45247, 11.0, 1.60311),  # 20
    (-61.40521, 15.0, None),
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, None),
    (0.0, 28.8, 1.647689),
    (0.0, 25.9, 1.846662),  # 25
    (0.0, 0.7, 1.516798),
    (0.0, 5.0, None),
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 29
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
