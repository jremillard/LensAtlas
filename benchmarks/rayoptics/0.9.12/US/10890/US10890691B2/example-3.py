"""Projection lens with an image inside, 15 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, 0.0, 0.002761684492818, 0.0, -6.246578073046e-05, 0.0, 4.140433330214e-07, 0.0, 1.850176020077e-08, 0.0, -1.251500588244e-10, 0.0, -8.19006875584e-12, 0.0, 1.051915766144e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, 0.001794225357163, 0.0, -0.0002297701275211, 0.0, 6.390504272154e-05, 0.0, -1.300027385378e-06, 0.0, -3.264024360673e-07, 0.0, 1.420116882346e-08, 0.0, 5.22491895614e-10, 0.0, 0.0, 0.0, 0.0),
    12: (-2.414363775, -0.004396915068565, 0.02009864308208, -0.005242062773915, -0.004077973441656, 0.0020848284793, 7.38630025775e-05, -0.0002174674833777, 5.91566861681e-05, -1.629313322487e-05, -4.57052231267e-06, 5.338692400288e-06, -3.640832533956e-07, -4.656011846753e-07, 6.458319004926e-08, 1.83759093939e-08, -3.164772063237e-09, -2.822921924114e-10, 5.396683695968e-11),
    13: (-0.146733433, -0.002101820325099, 0.01476005217856, 0.007396175716689, -0.007521450114392, -0.001231713511214, 0.002389216911711, -0.0002585819610699, -0.0003468681050614, 8.951217400914e-05, 2.330458142127e-05, -1.009324896771e-05, -4.706710030318e-07, 5.584816605192e-07, -2.462968978601e-08, -1.530278916891e-08, 1.442639082346e-09, 1.652754263186e-10, -2.087841199729e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (195.7142, 0.4975, 1.6779),  # 1
    (4.0109, 1.9993, None),
    (15.4926, 0.4704, 1.89286),
    (3.661, 2.024, None),
    (-4.3369, 3.2936, 1.804),  # 5
    (-6.2607, 0.0939, None),
    (9.5074, 1.1141, 1.801),
    (-29.7013, 7.1124, None),
    (41.289, 0.3764, 1.84666),
    (4.655, 2.7745, 1.59282),  # 10
    (-5.5334, 3.7706, None),
    (-36.4465, 1.4119, 1.58313),
    (-6.0679, 0.0937, None),
    (10.4561, 2.1548, 1.53775),
    (-19.5668, 7.7742, None),  # 15
    (-4.6604, 0.941, 1.80518),
    (17.1849, 3.7392, 1.68893),
    (-6.1674, 0.2538, None),
    (35.5107, 1.8035, 1.80518),
    (-16.3231, 8.7583, None),  # 20
    (0.0, 0.941, None),
    (-5.7953, 0.3769, 1.84666),
    (7.5245, 0.2447, None),
    (-59.2061, 1.4003, 1.59282),
    (-6.1572, 0.0472, None),  # 25
    (21.6801, 5.3374, 1.59282),
    (-5.9345, 0.0473, None),
    (8.6732, 1.3851, 1.62041),
    (26.5304, 1.788, None),
    (0.0, 8.7045, 1.63854),  # 30
    (0.0, 2.6384, None),
    (0.0, 0.5176, 1.51633),
    (0.0, 0.0, None),  # 33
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
