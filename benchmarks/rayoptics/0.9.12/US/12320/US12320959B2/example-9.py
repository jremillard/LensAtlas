"""US12320959B2/example-9: five-element f/1.38 miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
EPD = 2.72 / 1.38

L1 = L4 = L5 = (1.62, 23.5)
L2 = L3 = (1.63, 20.4)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.26, None),
    (1.6438, 0.5332, L1, -1.1939, 3.3515e-02, -1.3496e-01, 1.0344e+00, -4.6665e+00, 1.2295e+01, -1.9793e+01, 1.9021e+01, -1.0053e+01, 2.2464e+00),
    (3.917, 0.2445, None, -58.922, 6.8748e-02, 1.0533e-02, -1.283e+00, 5.0304e+00, -1.1148e+01, 1.4362e+01, -1.0541e+01, 4.0465e+00, -6.1154e-01),
    (-10.3252, 0.22, L2, 94.2597, -6.5808e-02, 1.4124e-01, -1.1196e+00, 4.2754e+00, -9.6897e+00, 1.2754e+01, -8.8351e+00, 2.6353e+00, -1.2329e-01),
    (-20.9459, 0.2287, None, 88.3212, -8.7968e-02, -1.8733e-01, 8.4501e-01, -2.0418e+00, 2.5427e+00, -1.4413e+00, 4.8103e-01, -4.7206e-01, 2.5968e-01),
    (5.0509, 0.468, L3, -22.3665, -1.8425e-01, 1.1686e-01, -1.1895e+00, 2.7016e+00, -3.3127e+00, 5.5505e-02, 4.1848e+00, -3.6948e+00, 1.0036e+00),
    (-11.8626, 0.2724, None, 5.3073, -1.1945e-01, 2.4789e-02, -1.4415e-01, -9.3056e-01, 3.9794e+00, -7.2512e+00, 7.3398e+00, -3.8651e+00, 8.1989e-01),
    (-1.3035, 0.536, L4, 0.0376, 4.5695e-02, 5.0535e-02, -5.1097e-02, -1.0897e-01, 2.1916e-01, 3.5354e-01, -7.3176e-01, 4.2109e-01, -8.0765e-02),
    (-0.7816, 0.1387, None, -2.1663, 2.6163e-01, -1.3026e+00, 3.2006e+00, -5.3286e+00, 6.0371e+00, -4.415e+00, 1.9473e+00, -4.6057e-01, 4.3406e-02),
    (-469.0, 0.65, L5, -99.0, 3.7527e-01, -1.3561e+00, 2.5635e+00, -3.2508e+00, 2.7666e+00, -1.5504e+00, 5.4698e-01, -1.0963e-01, 9.4761e-03),
    (1.2713, 0.4382, None, -4.5309, -9.1244e-02, 5.7211e-02, -3.0159e-02, 8.4017e-03, 3.5135e-04, -1.0458e-03, 2.9475e-04, -3.0063e-05, 6.2041e-07),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.1616, None),
]  # fmt: skip


def build(rows):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS))}
for number in range(1, 6):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2]))
print(json.dumps(out))
