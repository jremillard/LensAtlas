"""US12754396B2/example-1: sixteen-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 49.063
EPD = 24.25 / 2.58

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A12
    (41.9834, 3.8369, (1.717, 47.9)),
    (16.1337, 5.2136, None),
    (25.1324, 1.5754, (1.4971, 81.6), 0.0, 5.79806e-05, -4.42528e-07, 1.66842e-09, -3.20578e-12),
    (15.6138, 9.6047, None, 0.0, 4.55357e-05, -5.70145e-07, 1.02342e-09, 4.49052e-13, -2.1488e-14),
    (7761.9528, 3.5285, (1.497, 81.6)),
    (25.9284, 0.01, (1.56732, 42.8)),
    (25.9284, 9.0, (1.85026, 32.3)),
    (-539.9251, 2.1106, None),
    (-38.0451, 2.7531, (1.92119, 24.0)),
    (63.7007, 0.3146, None),
    (31.3407, 9.0, (1.81055, 41.1), 0.0, 1.88145e-05, 5.12576e-08, -5.68953e-11, -2.03347e-12, 7.15591e-15),
    (-104.9246, 1.4983, None, 0.0, 4.53099e-05, 1.00345e-07, 7.86047e-10, -5.743e-12, 1.08705e-14),
    (0.0, 1.0, None),
    (45.0974, 1.5, (1.801, 35.0)),
    (25.767, 0.01, (1.56732, 42.8)),
    (25.767, 6.8029, (1.55032, 75.5)),
    (-21.2814, 2.2316, None),
    (65.4234, 3.6545, (1.98612, 16.5)),
    (-1297.0611, 0.9152, None),
    (-192.0101, 1.5933, (1.68948, 31.0), 0.0, -1.04448e-05, 1.57072e-07, -1.11369e-09, 3.02164e-12),
    (26.0668, 8.9401, None, 0.0, -8.69629e-06, 1.42837e-07, -9.90342e-10, 2.50361e-12),
    (128.1058, 7.5865, (1.497, 81.6)),
    (-26.6454, 3.1613, None),
    (-42.9771, 2.9819, (1.77047, 29.7)),
    (40.8883, 0.01, (1.56732, 42.8)),
    (40.8883, 7.9738, (1.55332, 71.7)),
    (-58.3434, 15.8, None, 0.0, 1.55188e-05, -3.13592e-09, 7.20771e-12, -2.30043e-14),
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 1.5, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 13:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
# From surface 27: its own spacing, the plate, then the back focus behind surface 29.
out = {"f": fod.efl, "bf": ROWS[26][1] + ROWS[27][1] + fod.bfl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
