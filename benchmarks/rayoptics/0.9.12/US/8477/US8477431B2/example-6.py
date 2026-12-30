"""Miniature camera lens, 6 elements, 3.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-16.2704, 0.16985, -0.24427, 0.168734, -0.076849, 0.0461782, -0.0618927),
    2: (-1.0, -0.0766122, -0.0155709, -0.153159, 0.422633, -0.565162, 0.336529),
    4: (-3.22716, -0.0562365, -0.129026, 0.38822, -1.07229, 1.42087, -0.682936),
    5: (-1.0, -0.113301, -0.0915382, 0.203448, -0.463888, 0.454785, -0.113046),
    6: (-1.0, -0.16223, -0.0703087, 0.316268, -0.539799, 0.351097, 0.0),
    7: (-21.6254, -0.0972392, -0.0250975, 0.0661412, -0.115542, 0.0528599, 0.0),
    8: (40.2433, -0.16404, 0.0257548, -0.206456, 0.278366, -0.177295, 0.0588389),
    9: (256.629, -0.101165, 0.0143165, -0.0017861, 0.000854129, 0.0, 0.0),
    10: (3.17262, 0.028377, 0.00624502, 0.0025854, -0.00202839, 0.0, 0.0),
    11: (-3.38873, -0.142583, 0.153361, -0.133674, 0.070381, -0.0144554, 0.000649403),
    12: (-1.0, -0.0598789, -0.0153526, 0.00510897, -0.000949747, 0.000246254, -3.10254e-05),
    13: (-6.2709, -0.068287, 0.0253868, -0.00806198, 0.00149041, -0.000154892, 6.97045e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.13249, 0.364, 1.535),  # 1
    (4.4654, 0.052, None),
    (0.0, 0.135, None),
    (3.8651, 0.465, 1.53),
    (-4.1672, 0.05, None),  # 5
    (-14.5385, 0.25, 1.614),
    (4.4404, 0.413, None),
    (-6.6493, 0.441, 1.614),
    (-30.0035, 0.1, None),
    (-4.2018, 0.87, 1.53),  # 10
    (-0.83436, 0.073, None),
    (-9.5043, 0.737, 1.53),
    (0.99016, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.374, None),  # 15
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
