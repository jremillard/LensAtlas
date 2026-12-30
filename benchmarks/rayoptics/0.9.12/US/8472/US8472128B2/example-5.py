"""Miniature camera lens, 6 elements, 3.02 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.0, -0.159425, -0.214119, 0.0666167, -0.586568, 0.086464, -0.0868706),
    3: (-4.57116, -0.242321, -0.08949, 0.0338885, -0.1233, 0.0796735, -0.204201),
    4: (-20.0, -0.0859161, -0.0910599, 0.400208, -0.824052, 0.950218, -0.425936),
    5: (-6.87985, 0.0144314, -0.0740514, 0.181699, -0.338506, 0.322213, -0.127422),
    6: (-15.3094, -0.0998192, 0.0554182, 0.324501, -0.29402, 0.0777454, 0.0),
    7: (-20.0, -0.151147, -0.0367312, 0.119753, -0.0537421, 0.0400632, 0.0),
    8: (-13.712, 0.0436029, -0.0461614, -0.16843, 0.279571, -0.190913, 0.0497017),
    9: (0.0861598, 0.0436213, -0.0350616, 0.0092395, 0.00559138, -0.00445314, 0.0),
    10: (3.0, 0.0107644, -0.0141504, -0.00993786, 0.000758629, 0.000793272, 0.0),
    11: (-7.91197, 0.0720492, 0.0785192, -0.129113, 0.064716, -0.0170894, 0.00231976),
    12: (-1.0, -0.136287, 0.0280232, 0.00837914, -0.00558327, -0.000372498, 0.000346478),
    13: (-4.029, -0.1027, 0.041298, -0.0119706, 0.00176996, -0.000143329, 3.81563e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.039, None),  # 1
    (6.8625, 0.574, 1.514),
    (-1.31971, 0.1, None),
    (4.3097, 0.265, 1.65),
    (1.52015, 0.335, None),  # 5
    (-6.3761, 0.316, 1.583),
    (11.8822, 0.174, None),
    (7.4285, 0.664, 1.544),
    (-2.51655, 0.12, None),
    (-5.6971, 0.373, 1.53),  # 10
    (-0.879, 0.1, None),
    (3.1985, 0.28, 1.544),
    (0.57533, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.191, None),  # 15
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
