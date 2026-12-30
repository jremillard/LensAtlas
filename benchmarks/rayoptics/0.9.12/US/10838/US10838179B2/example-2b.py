"""Projection lens with an intermediate image, 7.46 mm, f/2.5, 135 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.2221014805, 0.00057304737453, -5.6897061273e-06, -4.0249849923e-07, 1.4847850208e-08, -3.1630909563e-11, -7.1031422861e-12, 9.7310993336e-14, 1.446996118e-15, -3.7877454409e-17, -3.9438567779e-20, 6.2092896389e-21, -2.6260719097e-23, -3.8434555784e-25, 2.718439033e-27),
    2: (-16.000001648, 0.00085671590755, -0.00010098974063, 1.5468968386e-05, -1.7913823233e-06, 1.4192118279e-07, -7.9073572376e-09, 3.188423403e-10, -9.437946415e-12, 2.0517742941e-13, -3.2351206356e-15, 3.5967469039e-17, -2.6722208863e-19, 1.190770997e-21, -2.4079416426e-24),
    9: (0.0, 0.0, -4.8932689363e-05, 0.0, 1.1659600714e-08, 0.0, 2.4584736304e-10, 0.0, -3.2048099681e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -4.2703972942e-05, 0.0, 7.6369345203e-09, 0.0, 3.390994365e-10, 0.0, -7.6316904201e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-16.000006838, -0.00018352703811, 7.572481006e-05, -9.3182164264e-06, 3.243488733e-07, 3.8965904404e-08, -4.56172806e-09, 9.3250995596e-11, 1.1486173647e-11, -7.7505816184e-13, 2.1899750816e-15, 1.3382691749e-15, -3.4102018743e-17, -6.7779022028e-19, 2.76268833e-20),
    18: (-4.3585276537, -0.00022740815058, 8.096899211e-05, -9.197186133e-06, 3.9735688741e-07, 2.682770563e-08, -4.017178133e-09, 1.4898900154e-10, 5.9424137899e-12, -7.5109893845e-13, 1.3494742326e-14, 1.0972162626e-15, -4.2748739079e-17, -3.6867006717e-19, 2.5397005616e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-45.2918, 5.0, 1.53158),  # 1
    (-1637.7166, 15.5147, None),
    (80.126, 3.8139, 1.58913),
    (30.291, 4.9436, None),
    (43.4922, 2.1225, 1.8919),  # 5
    (23.9833, 7.0501, None),
    (70.9595, 1.7361, 1.71299),
    (18.2324, 8.6885, None),
    (29.8905, 3.6571, 1.58573),
    (27.8914, 22.0721, None),  # 10
    (48.9527, 14.0009, 1.804),
    (-32.492, 2.0, 1.80518),
    (-78.5978, 18.2768, None),
    (51.8603, 11.1025, 1.497),
    (-23.0827, 1.5448, 1.84666),  # 15
    (-52.9491, 22.7616, None),
    (-44.7718, 4.4646, 1.6935),
    (-24.1589, 67.6099, None),
    (-163.6408, 12.9937, 1.7725),
    (-64.5328, 115.6168, None),  # 20
    (164.3957, 7.2654, 1.85026),
    (-348.1374, 70.0002, None),
    (25.9355, 9.911, 1.497),
    (-173.3571, 3.6793, 1.51742),
    (20.0589, 4.9101, None),  # 25
    (0.0, 10.3563, None),
    (-27.2389, 1.1992, 1.85478),
    (109.77, 0.2577, None),
    (178.0032, 4.2013, 1.497),
    (-34.2999, 0.1996, None),  # 30
    (91.9048, 5.1261, 1.497),
    (-36.0905, 41.2675, None),
    (87.7647, 7.9994, 1.89286),
    (-264.6701, 31.0168, None),
    (0.0, 29.0, 1.51633),  # 35
    (0.0, -0.0363, None),  # 36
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
out["f"] = focal_length(lens)
out["Bf"] = None  # this program cannot calculate it
print(json.dumps(out))
