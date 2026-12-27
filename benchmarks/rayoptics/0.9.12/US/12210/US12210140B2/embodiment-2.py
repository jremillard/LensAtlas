"""US12210140B2/embodiment-2: six-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 39.0

L1 = (1.5393, 52.29)
L2 = (1.6586, 20.35)
L3 = (1.5417, 50.35)
L4 = (1.6713, 19.24)
L5 = (1.5517, 44.39)
L6 = (1.557, 40.97)
FILTER = (1.5163, 64.14)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.05, None),
    (2.372, 0.456, L1, -1.1417, -5.1147e-02, 2.3486e-01, -3.5579e+00, 2.5377e+01, -1.1389e+02, 3.2244e+02, -5.6256e+02, 5.5223e+02, -2.3314e+02),
    (-14.163, 0.283, None, -11.27, -1.362e-01, 3.0859e-01, -4.1559e+00, 2.8638e+01, -1.199e+02, 3.0708e+02, -4.7012e+02, 3.9437e+02, -1.3913e+02),
    (5.45, 0.3, L2, 2.7413, -2.0861e-01, 1.7726e-01, -4.6157e-01, 9.3103e-01, -6.1081e-01, -6.1914e-01, 1.0245e+00, 4.7436e-02, -3.8013e-01),
    (2.372, 0.187, None, -0.051601, -2.2633e-01, 3.5796e-01, -1.4319e+00, 4.8014e+00, -1.1723e+01, 1.9382e+01, -2.0275e+01, 1.2067e+01, -3.0733e+00),
    (5.922, 0.649, L3, 0.35912, -1.4164e-01, 2.6909e-01, -1.2409e+00, 4.0944e+00, -9.895e+00, 1.5836e+01, -1.5949e+01, 9.1718e+00, -2.263e+00),
    (-4.819, 0.215, None, 3.9691, -3.0203e-01, 7.0202e-01, -1.5162e+00, 1.9452e+00, -1.3806e+00, 3.2573e-01, 1.1191e-01, -2.2048e-02, -1.6806e-02),
    (-1.216, 0.3, L4, -0.01264, -4.0189e-01, 2.4245e+00, -6.4403e+00, 1.1003e+01, -1.2496e+01, 9.2838e+00, -4.2637e+00, 1.0809e+00, -1.0902e-01),
    (-1.94, 0.068, None, -0.22006, -5.227e-01, 1.9351e+00, -4.6124e+00, 7.5919e+00, -8.5906e+00, 6.4881e+00, -3.0971e+00, 8.4186e-01, -9.8933e-02),
    (2.765, 0.537, L5, -8.6863, 1.7615e-01, -4.4268e-01, 4.6124e-01, -2.3643e-01, -1.4139e-02, 7.0248e-02, -3.1117e-02, 5.7946e-03, -4.1596e-04),
    (-14.218, 0.023, None, 11.493, 4.8558e-01, -1.1567e+00, 1.5108e+00, -1.2403e+00, 6.5019e-01, -2.186e-01, 4.5683e-02, -5.3974e-03, 2.7565e-04),
    (0.922, 0.403, L6, -4.3262, -3.3506e-01, -3.9414e-02, 2.4246e-01, -1.6651e-01, 5.5013e-02, -9.7138e-03, 8.5495e-04, -2.3749e-05, -7.9619e-07),
    (0.623, 0.329, None, -3.3306, -2.726e-01, 2.02e-01, -1.0038e-01, 3.1325e-02, -5.0773e-03, 1.7469e-05, 1.4058e-04, -2.1685e-05, 1.0833e-06),
    (0.0, 0.21, FILTER),
    (0.0, 0.64, None),
]  # fmt: skip


def build(rows, epd, angle):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 3.258 / 2.4, HALF_FIELD)
out = {"f": focal_length(lens)}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
