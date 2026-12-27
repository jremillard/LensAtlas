"""US12392992B2/embodiment-2: eight-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

D_NM = 587.5618
HALF_FIELD = 60.0

L1 = L2 = (1.8061, 40.7)
L3 = L4 = (1.59282, 68.6)
L5 = L7 = (1.56732, 42.8)
L6 = (1.92286, 20.9)
L8 = (1.72916, 54.7)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (5.8672, 1.47, L1, 0.24254, -3.72448e-03, 3.6441e-07, 4.29785e-06, -1.4395e-07),
    (2.8763, 2.9491, None, -3.10503, 7.07333e-03, -1.05225e-03, 1.03201e-04, -3.17322e-06),
    (-5.3975, 4.0381, L2, 1.05412, -8.04282e-04, 6.37489e-05, 5.83983e-06, -5.99813e-08),
    (-6.9947, -0.0528, None, 0.0, 2.22241e-04, 2.22692e-05, 2.0764e-07, 8.2234e-08),
    (0.0, 0.5, None),
    (16.8571, 4.4811, L3),
    (-7.4748, 1.2091, None),
    (17.6446, 4.0878, L4),
    (-5.7392, 0.005, L5),
    (-5.7392, 0.6, L6),
    (-19.4034, 0.005, L7),
    (-19.4034, 1.4464, L8),
    (-12.5368, 5.255584, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=4.856 / 1.63)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 5:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]


def chief_ray(z_enp):
    """Chief ray through the real entrance pupil at z_enp (wide-angle aiming)."""
    fld.aim_info = z_enp
    return trace.trace_base(opm, [0.0, 0.0], fld, D_NM)[0]


# The package's own pupil search fails at 60 degrees: solve for the stop center (surface 5).
ray = chief_ray(brentq(lambda z: chief_ray(z)[5][0][1], 2.5, 3.5))
out = {"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
