"""Miniature camera lens, 7 elements, 1.122 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.056  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (3.169042, 0.0120349, -0.00447045, -0.00275433, 0.000593702, -2.65948e-06, -2.82817e-06, 3.69432e-07),
    4: (-0.697011, -0.0934643, 0.00445539, -0.118349, -0.388768, 0.311568, 0.08673, 0.0),
    5: (-14.536673, 0.464017, -1.0058, 1.33799, -1.05032, 0.050037, 0.191012, 0.0670344),
    6: (15.351812, 0.184336, -0.167471, 1.55373, -2.67437, -2.77134e-11, -2.54484e-12, -2.57489e-13),
    8: (-11.720066, 0.124242, -0.338828, 1.26348, -1.13609, 2.20196e-10, 6.14282e-12, 8.35866e-13),
    9: (0.368388, 0.0939502, 0.0731963, -0.374933, 1.00279, -1.63502e-07, -2.59908e-08, -4.81175e-09),
    10: (9.609593, -0.0249548, -0.102427, 0.0928604, 0.00853601, -0.0980229, 0.0235361, -0.0155101),
    11: (-0.392075, 0.0902672, 0.0123536, 0.00194594, -0.028815, 0.0240951, 0.00550832, -0.00434572),
    12: (-3.308583, 0.212772, -0.389706, 0.282509, -0.172787, -0.0425827, 0.0575821, -0.00368409),
    13: (-4.951383, 0.379219, -0.262061, 0.0680933, -0.000927615, -0.00237555, -0.00101668, 0.000639924),
    14: (-3.584649, -0.104569, -0.100895, -0.00212065, 0.0136775, 0.00223811, 0.000456626, -0.000363053),
    15: (-0.987273, -0.217406, -0.00944872, 0.0279297, -0.00670624, -0.00106503, -0.00013413, 0.000153325),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.25189, 0.8, 1.516798),  # 1
    (2.32022, 0.5, None),
    (3.32394, 0.4, 1.5441),
    (0.73295, 0.243876, None),
    (1.46374, 0.516576, 1.651),  # 5
    (2.53788, 0.264787, None),
    (0.0, 0.1, None),
    (3.61692, 0.562691, 1.5441),
    (-1.08645, 0.1, None),
    (5.19788, 0.792388, 1.5441),  # 10
    (-1.01321, 0.05, None),
    (-0.57192, 0.4, 1.651),
    (-1.4192, 0.073161, None),
    (0.83681, 0.388516, 1.5441),
    (1.11869, 0.248005, None),  # 15
    (0.0, 0.11, 1.516798),
    (0.0, 0.656748, None),  # 17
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
