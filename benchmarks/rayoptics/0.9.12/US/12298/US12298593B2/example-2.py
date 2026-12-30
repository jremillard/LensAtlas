"""Wide-angle lens, 13 elements, 20.4 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 8.02959e-06, 2.44201e-09, 1.15819e-11, -5.28374e-15, 2.0308e-17),
    19: (-1.0, -3.96671e-05, -9.87679e-08, 2.89585e-11, -4.23597e-12, -1.7965e-16),
    23: (0.5084, 0.000122824, -8.31232e-07, 5.29431e-09, -2.1401e-11, 3.563e-14),
    25: (0.0, -8.30036e-05, 4.42223e-07, -2.36224e-09, 7.62005e-12, -9.6482e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.6637, 2.3, 1.744),  # 1
    (29.1933, 8.8855, None),
    (80.9611, 2.0, 1.58887),
    (18.6119, 11.2072, None),
    (363.7622, 4.9254, 1.903658),  # 5
    (-101.1501, 2.7468, None),
    (-54.6987, 5.0, 1.62004),
    (32.2537, 8.4862, 1.8515),
    (1296.4983, 0.2, None),
    (45.2794, 5.998, 1.8515),  # 10
    (-141.1734, 5.7481, None),
    (0.0, 0.0, None),
    (41.5816, 4.4074, 1.49782),
    (-76.5015, 1.2, 1.80809),
    (129.2012, 4.155, None),  # 15
    (0.0, 2.0, None),
    (340.8668, 1.2, 1.48749),
    (102.221, 6.4768, None),
    (-96.3223, 2.0483, 1.860999),
    (-78.6357, 1.393, None),  # 20
    (60.1667, 7.9457, 1.49782),
    (-18.5027, 3.7053, None),
    (-27.6858, 1.3, 1.68948),
    (44.6169, 1.9137, None),
    (37.7956, 2.4912, 1.832199),  # 25
    (0.0, 16.6751, None),
    (0.0, 1.6, 1.5168),
    (0.0, 1.0, None),  # 28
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[24:-1])
print(json.dumps(out))
