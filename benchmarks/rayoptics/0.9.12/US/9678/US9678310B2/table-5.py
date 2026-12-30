"""Miniature camera lens, 4 elements, 3.28 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.25364831, -0.07753118, 1.2291438, -7.8086978, 25.493056, -39.257511, 10.109932, 0.0),
    3: (549.10111, -0.077916259, 1.1580918, -8.0037672, -3.2910059, 48.825625, -53.320887, 0.0),
    4: (-177.4651, 0.36184422, 0.17638199, -3.3506962, -14.906025, 64.462794, -44.088031, 0.0),
    5: (56.802279, 0.94031723, -1.7346081, 4.1298659, 2.8621841, -40.818628, 89.829881, 0.0),
    6: (-3.8980496, -0.29718521, -0.051341042, -1.396285, -5.5220011, 10.09691, 42.807378, -93.219929),
    7: (-2.2456465, -0.15497952, -0.11631991, -0.82951567, 0.49274804, 1.0709023, 0.7497129, -1.5027177),
    8: (-565.71673, -0.5725547, 0.21662849, 0.047834559, -0.014041772, -0.0056061872, -0.00088286172, 0.00035631882),
    9: (-2.4328185, -0.52468297, 0.3556356, -0.17762108, 0.040696121, 0.00093405871, -0.0019104675, -3.8773448e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (0.904212, 0.430212, 1.54),
    (15.379767, 0.049238, None),
    (-3.541585, 0.154405, 1.63),
    (5.81208, 0.649693, None),  # 5
    (-1.353189, 0.266346, 1.54),
    (-0.986605, 0.452364, None),
    (-6.699546, 0.305318, 1.53),
    (1.732706, 0.199933, None),
    (0.0, 0.3, 1.52),  # 10
    (0.0, 0.414, None),  # 11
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
