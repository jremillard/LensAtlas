"""US9279958B2/example-2: miniature camera lens, 6 elements, 2.825 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.825 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.25406, 1.03848, (1.54488, 54.87)),  # 1
    (5.48929, 1.03794, None),
    (5.13311, 0.45893, (1.63361, 23.62)),
    (11.33605, 1.19535, None),
    (0.0, 0.09177, None),  # 5: stop
    (2.43283, 0.7631, (1.54488, 54.87)),
    (-2.80994, 0.27592, None),
    (-3.40196, 0.48328, (1.63361, 23.62)),
    (4.59398, 0.52373, None),
    (-13.68936, 1.397, (1.54488, 54.87)),  # 10
    (-0.86292, 0.08152, None),
    (200.0, 0.60132, (1.54488, 54.87)),
    (1.18062, 0.63328, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.54962, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    1: (-0.942426452, 8.1890968e-02, -1.4195925e-01, 2.2795032e-01, -2.4608825e-01, 1.6374093e-01, -6.7292909e-02, 1.6732229e-02, -2.3093749e-03, 1.3569096e-04),
    2: (-0.29700287, 4.2277983e-01, -1.8637528e+00, 4.7267616e+00, -7.0054456e+00, 6.4074773e+00, -3.6754846e+00, 1.2842471e+00, -2.4861237e-01, 2.0337037e-02),
    3: (-1.97581428, 9.2319513e-02, -1.3299679e-02, 1.819799e-01, -8.8337398e-01, 1.6050015e+00, -1.5212513e+00, 7.7890197e-01, -2.0596278e-01, 2.2937483e-02),
    4: (-1.3288682, 5.913263e-03, 6.8180854e-01, -2.3439766e+00, 4.1757189e+00, -4.3141708e+00, 2.5086141e+00, -7.2549549e-01, 4.9825167e-02, 1.4692655e-02),
    6: (1.813946, 5.4270985e-02, -5.4770952e-01, 4.0159752e+00, -1.6322995e+01, 3.9377569e+01, -5.8762645e+01, 5.3273144e+01, -2.6865011e+01, 5.7085864e+00),
    7: (-6.9875789, 2.9466781e-01, -4.4618408e+00, 2.6538542e+01, -9.0325018e+01, 1.8887761e+02, -2.4776805e+02, 1.9881915e+02, -8.9264849e+01, 1.7167279e+01),
    8: (4.8435369, 1.8940624e-01, -3.5691174e+00, 1.7736169e+01, -5.1746661e+01, 9.4080079e+01, -1.0797754e+02, 7.5799118e+01, -2.9568327e+01, 4.9295607e+00),
    9: (-2.0955538, -1.9126058e-01, 7.4741895e-01, -2.5525406e+00, 5.0193433e+00, -5.8967899e+00, 4.011234e+00, -1.2490591e+00, -6.7099609e-02, 1.1065354e-01),
    10: (-2.4470297, 1.4685638e-01, -1.0691672e+00, 3.5654333e+00, -7.0944876e+00, 9.0449528e+00, -7.6607888e+00, 4.2107467e+00, -1.3702376e+00, 1.9890314e-01),
    11: (-3.4304474, 8.7752849e-01, -5.5571326e+00, 1.6263129e+01, -2.9258886e+01, 3.4166091e+01, -2.594839e+01, 1.2375768e+01, -3.3703335e+00, 3.999746e-01),
    12: (-7.9979736, 1.0506603e+00, -3.8021e+00, 6.9037127e+00, -7.9701957e+00, 6.0090848e+00, -2.9278488e+00, 8.9104892e-01, -1.5473804e-01, 1.1748982e-02),
    13: (-6.5805058, 5.5671621e-01, -2.1385359e+00, 3.6908467e+00, -3.8765813e+00, 2.6172124e+00, -1.1374236e+00, 3.0774037e-01, -4.7182205e-02, 3.1270684e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
