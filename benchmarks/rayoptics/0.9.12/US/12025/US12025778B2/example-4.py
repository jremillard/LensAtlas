"""Miniature camera lens, 7 elements, 4.285 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.05959662, -0.005388128, 0.01360759, -0.05143389, 0.08478375, -0.09091267, 0.05809972, -0.02160555, 0.003359683),
    2: (-14.17538, -0.04306502, 0.09288308, -0.2325622, 0.3534198, -0.3510032, 0.2132389, -0.07148945, 0.010070979),
    3: (-15.52685, -0.08663062, 0.1605935, -0.3452469, 0.5907441, -0.6559703, 0.4479719, -0.1672602, 0.025994699),
    4: (-3.949547, -0.08211001, 0.1383647, -0.2641935, 0.4599045, -0.5076743, 0.3237747, -0.08923737, 0.002865033),
    5: (2.223813, -0.04707033, 0.03782876, -0.2255185, 0.5291208, -0.7300271, 0.6097782, -0.2587448, 0.043055003),
    6: (10.17907, -0.01144238, -0.02988196, 0.07285914, -0.2239369, 0.3867412, -0.3403894, 0.1582813, -0.027352427),
    7: (82.82273, -0.07058935, 0.1455709, -0.8025071, 1.95555, -2.930747, 2.664231, -1.328059, 0.278695839),
    8: (20.77555, -0.04683581, 0.3236939, -1.407217, 3.032509, -3.988372, 3.151408, -1.358967, 0.245214958),
    9: (-2.86404, 0.003741685, 0.03250115, -0.3738043, 0.9384328, -1.290963, 0.9983598, -0.4024315, 0.065180072),
    10: (38.62747, 0.01299731, -0.3772109, 0.7125089, -0.7442798, 0.4665404, -0.1693862, 0.0326493, -0.002582809),
    11: (-26.38186, 0.1205689, -0.4049356, 0.5527146, -0.526659, 0.3282138, -0.1282097, 0.02804537, -0.002569597),
    12: (-40.61633, 0.00734504, -0.02956014, 0.008087935, 0.0004022267, -0.001143148, 0.0003729914, -5.312028e-05, 2.946e-06),
    13: (-0.9242441, -0.3564973, 0.150176, -0.03346026, 0.004075485, -0.0002106308, -6.300106e-06, 1.245585e-06, -4.1e-08),
    14: (-0.9893056, -0.2639672, 0.1227534, -0.04522021, 0.0115704, -0.001886107, 0.0001848884, -9.910713e-06, 2.23e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7749, 0.6614, 1.544),  # 1
    (5.4674, 0.0638, None),
    (3.0715, 0.1699, 1.661),
    (2.0051, 0.1569, None),
    (2.843, 0.3189, 1.544),  # 5
    (6.8926, 0.4019, None),
    (-10.4787, 0.2975, 1.544),
    (-5.8824, 0.1698, None),
    (-3.5607, 0.2493, 1.65),
    (-10.3932, 0.1725, None),  # 10
    (3.5661, 0.6381, 1.639),
    (4.2393, 0.1897, None),
    (1.895, 0.6222, 1.534),
    (1.5091, 0.2664, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.6483, None),  # 16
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
