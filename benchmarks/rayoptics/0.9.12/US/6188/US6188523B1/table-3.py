"""Wide projection lens with two groups far apart, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.64015e-06, -3.56449e-09, 1.18344e-12, -9.73954e-17),
    2: (0.0, -7.77681e-07, 6.41805e-09, -1.23508e-11, 3.13638e-15),
    3: (0.0, -7.05832e-06, 2.52548e-09, -2.72325e-13, 1.72113e-16),
    4: (0.0, -1.64658e-06, 3.82232e-09, -1.22384e-12, 7.94269e-15),
    13: (0.0, -6.83769e-07, -3.25706e-09, 6.38592e-12, -5.40434e-15),
    14: (0.0, 2.66751e-06, -2.39591e-09, 5.30429e-12, -4.29706e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-329.317, 5.5, 1.492),  # 1
    (38.141, 16.157, None),
    (157.637, 5.5, 1.492),
    (82.975, 10.458, None),
    (-124.47, 3.5, 1.603),  # 5
    (61.627, 32.645, None),
    (108.304, 6.88, 1.923),
    (0.0, 96.448, None),
    (0.0, 0.867, None),
    (96.969, 14.956, 1.497),  # 10
    (-46.354, 3.5, 1.806),
    (115.154, 1.488, None),
    (106.63, 11.321, 1.492),
    (-76.609, 0.1, None),
    (0.0, 11.403, 1.603),  # 15
    (-66.319, 4.5, 1.755),
    (0.0, 16.876, 1.603),
    (-55.738, 0.1, None),
    (105.067, 14.44, 1.67),
    (-124.434, 4.0, None),  # 20
    (0.0, 30.741, 1.517),
    (0.0, 1.034, None),
    (0.0, 27.184, 1.517),
    (0.0, 1.843, None),
    (0.0, 0.675, 1.523),  # 25
    (0.0, 0.001, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
