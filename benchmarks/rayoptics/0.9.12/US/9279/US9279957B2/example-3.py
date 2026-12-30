"""Miniature camera lens, 5 elements, 4.137 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.6145923, 0.27924291, -0.055785213, -0.075850758, 0.15387567, 0.078745435, -0.10903667),
    3: (-4063.7471, -0.01515151, 0.085990937, 0.019749686, 0.072639462, -0.19649917, 0.013878199),
    4: (-1055.1664, -0.078443143, 0.415772, -0.20934775, -0.42990276, 0.77773677, -0.52976854),
    5: (4.440032, -0.14568637, 0.553139, -0.77122315, 0.544504, 0.32619409, -0.86573255),
    6: (8.6526194, -0.28952538, -0.060869535, 0.29148312, 0.16556166, -0.064690724, -0.21180539),
    7: (44.848148, -0.28550165, 0.084803519, -0.021646586, 0.18581169, 0.16846583, -0.22288715),
    8: (38.075266, -0.11173461, 0.007329746, -0.047749954, 0.033505509, 0.00079572918, -0.0022633586),
    9: (-4.2952895, 0.027084846, 0.026162253, -0.029561382, 0.0075720451, 0.00013317611, -0.00018863793),
    10: (-6.4482134, 0.03192775, -0.0074650758, 0.0016950727, -0.00012148648, 3.165413e-06, 7.1151479e-07),
    11: (-57.444979, -0.06113174, 0.0063802384, -0.0018227098, 0.00052387716, -5.77912e-06, -6.5142877e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.351, None),  # 1
    (1.16356, 0.508, 1.544),
    (12.77653, 0.053, None),
    (8.3663, 0.2, 1.634),
    (1.86361, 0.482, None),  # 5
    (-9.7163, 0.215, 1.634),
    (-9.94789, 0.621, None),
    (-15.8501, 0.365, 1.544),
    (-0.92052, 0.166, None),
    (-1.09965, 0.2, 1.544),  # 10
    (3.19024, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.601, None),  # 13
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
