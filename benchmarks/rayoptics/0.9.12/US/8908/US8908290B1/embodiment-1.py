"""Wide-angle lens, 6 elements, 4.06 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1144, -0.020834, 0.012558, 0.036151, -0.13596, 0.13331, -0.046821),
    3: (-1.0513, -0.092928, 0.048888, -0.037445, -0.0096573, 0.00774, -0.0017595),
    4: (-4.4327, -0.066655, 0.04002, -0.020628, -0.040984, 0.041669, -0.015903),
    5: (-4.3244, -0.023987, -0.0031049, 0.010888, -0.023406, 0.013295, -0.0032276),
    6: (-0.21236, -0.0322, -0.0046754, 0.01174, -0.025209, 0.011029, -0.0012511),
    7: (4.0652, -0.017052, -0.018263, -0.007405, 0.022359, -0.013812, 0.0027955),
    8: (-1.3509, 0.23182, -0.42135, 0.42454, -0.22083, 0.058851, -0.0064453),
    9: (-1.6264, 0.055705, -0.10586, 0.087736, -0.031551, 0.0053648, -0.00035657),
    10: (-13.564, 0.0093293, 0.0023567, -0.0034171, 0.00090828, -0.00012427, 6.6753e-06),
    11: (-8.8205, 0.055196, -0.012027, -7.4326e-05, 0.00036704, -5.4319e-05, 2.5412e-06),
    12: (-2.4409, -0.044831, -0.0062553, 0.0037667, -0.00054845, 3.4249e-05, -7.9687e-07),
    13: (-1.8131, -0.071533, 0.01351, -0.0015594, 0.00011445, -4.9912e-06, 9.6113e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (3.2, 0.398, 1.544),
    (3.719, 0.149, None),
    (2.207, 0.38, 1.544),
    (2.539, 0.254, None),  # 5
    (6.116, 0.923, 1.544),
    (-3.721, 0.475, None),
    (-0.812, 0.394, 1.64),
    (-1.746, 0.05, None),
    (2.655, 0.865, 1.544),  # 10
    (-5.179, 0.06, None),
    (1.421, 0.545, 1.544),
    (1.16, 1.2, None),
    (0.0, 0.375, 1.517),
    (0.0, 0.395, None),  # 15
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
