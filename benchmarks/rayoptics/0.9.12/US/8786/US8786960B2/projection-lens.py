"""Wide-angle projection lens with an intermediate image. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.869414, -5.6766135e-06, 6.710797e-09, 4.5219246e-11, -9.3797e-14),
    4: (-0.874398, 3.671089e-05, -6.0716621e-07, 7.4490543e-09, 6.54644e-11),
    15: (0.0, -3.5239971e-05, 7.3037958e-08, -1.3421778e-09, 4.3058e-11),
    16: (78.14662, 0.00019375612, -3.5658397e-07, -3.8031775e-09, 3.2154e-11),
    21: (0.0, -5.9692402e-06, 1.6985499e-08, -4.2691401e-12, 5.58868e-15),
    22: (0.0, 7.4073972e-07, 1.0413515e-08, 5.5746464e-13, -5.64818e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.06606, 5.272504, 1.68958),  # 1
    (21.30475, 8.367978, None),
    (31.26146, 5.948414, 1.525279),
    (4.786218, 13.76557, None),
    (-21.69245, 7.906239, 1.832965),  # 5
    (-21.53599, 0.1, None),
    (13.91317, 3.177834, 1.775537),
    (40.85748, 4.47584, None),
    (42.27139, 4.368551, 1.67094),
    (-30.91106, 1.5127097, None),  # 10
    (-12.24696, 0.9066472, 1.822245),
    (9.536797, 0.0, None),
    (9.536797, 6.546637, 1.619947),
    (-10.67999, 0.722571, None),
    (18.43627, 3.557267, 1.525279),  # 15
    (90.93849, 4.411336, None),
    (55.93953, 6.356561, 1.587741),
    (-24.6997, 37.074038, None),
    (-129.7242, 8.71868, 1.729012),
    (-28.94021, 2.42097, None),  # 20
    (-23.69624, 9.86332, 1.525279),
    (-27.87469, 7.582576, None),
    (131.1792, 5.283994, 1.729005),
    (-67.72005, 22.16469, None),
    (19.61797, 4.477494, 1.739269),  # 25
    (-24.64388, 0.0, None),
    (-24.64388, 0.65, 1.764658),
    (12.0476, 2.370708, None),
    (0.0, 16.06013, None),
    (125.8047, 4.929989, 1.72901),  # 30
    (-22.14781, 0.0, None),
    (-22.14781, 0.65, 1.571647),
    (43.51427, 1.484429, None),
    (72.23517, 5.872331, 1.834),
    (-29.12338, 24.6708, None),  # 35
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
