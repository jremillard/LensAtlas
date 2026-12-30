"""Miniature camera lens, 8 elements, not given mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-32.15077, 0.02149395, -0.01444853, 0.07420117, -0.1221903, 0.1185145, -0.05880356, 0.01184292),
    5: (-0.7636205, 0.02766981, 0.02919632, -0.06423816, 0.104897, -0.09062776, 0.04322191, -0.008363963),
    8: (3.878958e-08, 0.03788099, 0.03440809, -0.05403236, 0.03743073, -0.0163912, 0.004358374, -0.0005327385),
    9: (7.124443, -0.005745587, 0.3517147, -0.4710817, 0.2871872, -0.09049588, 0.01355124, -0.0006567764),
    10: (-1.227356, -0.01919093, 0.162843, -0.2061262, 0.09931891, -0.01333106, -0.003859533, 0.0009971674),
    11: (-55.64471, -0.01008863, -0.239942, 0.5312531, -0.4972461, 0.2426116, -0.06158163, 0.006537202),
    12: (7.106907, -0.04663305, 0.2024395, -0.149063, 0.04726705, -0.01171891, 0.002908081, -0.0002247838),
    13: (5.276954, -0.6102482, 1.161389, -1.073806, 0.5600091, -0.1678632, 0.02639784, -0.001562568),
    14: (-0.2049695, -0.4791887, 1.189609, -1.191766, 0.6979163, -0.2433602, 0.04668541, -0.003734914),
    15: (-1.4365, 0.06815756, 0.001686681, 0.1331267, -0.1798626, 0.1148025, -0.03714385, 0.004805747),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.141559685, 2.49, 2.002),  # 1
    (-14.07741511, 0.025, None),
    (10000.0, 0.025, None),
    (-56.85251541, 0.648, 1.584),
    (-2.233124039, 0.025, None),  # 5
    (10000.0, 2.7, 1.773),
    (10000.0, 0.1, None),
    (39.98145881, 0.761, 1.544),
    (-4.782707354, -0.13, None),
    (6.380979398, 0.8, 1.515),  # 10
    (-10.41205453, 0.062, None),
    (-4.802121617, 0.8, 1.544),
    (-5.127469422, 0.128, None),
    (-1.630877563, 0.8, 1.661),
    (-2.116458614, 0.05, None),  # 15
    (0.0, 0.215, 1.517),
    (0.0, 1.73, None),  # 17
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
