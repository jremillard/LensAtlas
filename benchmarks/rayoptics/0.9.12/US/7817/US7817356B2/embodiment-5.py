"""Camera lens, 4 elements, 4.447 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.931905784, -0.022728129, 0.00754404, -0.120882615, 0.190255382, -0.170569182),
    2: (1.685468226, -0.062591768, 0.025905657, 0.007932732, -0.032116234, 0.001586222),
    3: (-109.5858235, -0.125032296, 0.117629109, -0.019028182, -0.010952473, 0.00199426),
    4: (-0.8464768, -0.011942677, -0.006390796, 0.024094875, -0.008536555, -0.000194419),
    5: (3.137785171, 0.135900298, -0.056422518, 0.009269688, 0.001783958, -0.00027557),
    6: (-1.620331273, 0.104272272, -0.037903127, 0.004095903, 0.000266103, 6.53813e-05),
    7: (-2.053674981, -0.050474781, 0.006059712, -0.000401431, 1.32845e-05, 6.5162e-07),
    8: (-4.089670435, -0.02517803, 0.002405567, -0.000181207, -3.49023e-06, 1.7108e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.249, 0.819, 1.53116),  # 1
    (-2.735, 0.151, None),
    (-6.667, 0.479, 1.58547),
    (3.408, 0.703, None),
    (-3.176, 0.727, 1.53116),  # 5
    (-1.4, 0.192, None),
    (2.102, 0.657, 1.53116),
    (1.131, 1.005, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.827, None),  # 10
    (0.0, -0.002633, None),  # 11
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
