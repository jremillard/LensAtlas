"""US12372745B2/embodiment-6: five-element miniature wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 40.0

L1 = (1.705, 28.21)
L2 = (1.569, 55.03)
L3 = (1.671, 19.243)
L4 = (1.667, 26.82)
L5 = (1.636, 23.785)
FILTER = (1.517, 64.167)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (2.689, 0.3, L1, -58.928, 4.4495e-01, -1.3087e+00, 4.7204e+00, -1.4469e+01, 3.398e+01, -5.7934e+01, 6.5025e+01, -4.2288e+01, 1.1812e+01),
    (2.493, 0.239, None, -6.9883, 2.5989e-01, 4.6335e-01, -5.8859e+00, 4.9415e+01, -2.3579e+02, 6.8101e+02, -1.1808e+03, 1.1341e+03, -4.7197e+02),
    (0.0, 0.003, None),  # 3, stop
    (25.86, 0.559, L2, -2.4868, 2.7189e-02, -1.0735e-01, 8.5261e-01, -1.0003e+00, -2.0885e+01, 1.5102e+02, -4.7267e+02, 7.291e+02, -4.5533e+02),
    (-1.55, 0.165, None, -3.4318, -2.4262e-01, -2.5421e-01, 7.8914e+00, -6.3493e+01, 2.8389e+02, -7.7186e+02, 1.2627e+03, -1.1446e+03, 4.4165e+02),
    (7.571, 0.322, L3, 70.968, -2.9026e-01, 4.8285e-01, 8.2332e-01, -9.3025e+00, 3.4744e+01, -7.4383e+01, 9.4054e+01, -6.5493e+01, 1.9322e+01),
    (2.575, 0.819, None, -4.916, -1.8842e-01, 2.5568e-01, 4.1733e-01, -3.59e+00, 1.1271e+01, -2.0611e+01, 2.2502e+01, -1.3639e+01, 3.5375e+00),
    (-4.416, 0.536, L4, -3.1536, 5.0397e-02, -2.4554e-01, 6.2226e-01, -7.5471e-01, 2.9012e-01, 3.6534e-01, -5.211e-01, 2.5773e-01, -4.8046e-02),
    (-1.442, 0.51, None, -1.2872, 7.5952e-02, -3.3895e-01, 9.6613e-01, -1.6675e+00, 1.9749e+00, -1.6025e+00, 8.4663e-01, -2.5687e-01, 3.3251e-02),
    (4.428, 0.364, L5, -10.891, -4.864e-01, -9.8438e-02, 1.4283e+00, -2.5679e+00, 2.4662e+00, -1.4369e+00, 5.0601e-01, -9.8501e-02, 8.0881e-03),
    (1.02, 0.334, None, -1.1663, -7.4984e-01, 8.468e-01, -6.8497e-01, 3.8468e-01, -1.4909e-01, 3.8986e-02, -6.5541e-03, 6.3899e-04, -2.7445e-05),
    (0.0, 0.21, FILTER),
    (0.0, 0.439, None),
]  # fmt: skip


def build(rows, epd, angle, stop):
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
        if i == stop:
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


lens = build(ROWS, 3.441 / 2.6, HALF_FIELD, stop=3)
out = {"f": focal_length(lens)}
for number, first in enumerate((0, 3, 5, 7, 9), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0, stop=1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
