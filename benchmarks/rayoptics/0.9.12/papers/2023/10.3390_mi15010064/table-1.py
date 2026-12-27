"""10.3390_mi15010064/table-1: three-element lens with a curved image. RayOptics 0.9.12."""

import json

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.56
HALF_FIELD = 32.0
ANGLES = (0, 5, 10, 15, 20, 25, 32)
IMAGE_RADIUS = -3.72562

N_FK51A = (1.48656, 84.468)
SF4 = (1.75620, 27.580)
P_SF8 = (1.68893, 31.250)

ROWS = [  # radius (0 is flat), thickness, glass, K, A (r^4), B, C, D (r^10)
    (0.60809, 0.32193, N_FK51A, -5.0530e-01, 1.5254e-01, 1.44297, -4.21545, 1.3683e01),
    (1.71796, 0.15826, None, 3.18955, 1.7895e-03, 1.2202e-01, -9.9545e-01, -5.2982e-01),
    (0.0, 0.18291, None),
    (2.05032, 0.15, SF4, 2.70553, -6.4165e-01, -5.88438, 3.1152e01, -1.8758e02),
    (1.48313, 0.42407, None, 5.65199, -4.7730e-01, -1.51130, -2.27032, 2.8802e-01),
    (2.22951, 0.26284, P_SF8, -1.000e02, -5.7731e-01, 7.0377e-01, -2.1970e-01, -4.5454e-02),
    (1.50771, 0.5, None, -8.5819e01, -3.9086e-01, -5.8701e-02, 1.4844e-01, -7.1665e-02),
]


def build(rows, stop=1, epd=0.01, angles=(0.0, 1.0)):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(angles), flds=list(angles))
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


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, stop=3, epd=0.7348, angles=ANGLES)
image = lens["seq_model"].ifcs[-1]
image.profile_cv = 1 / IMAGE_RADIUS
fields = dict(zip(ANGLES, lens["optical_spec"]["fov"].fields))


def landing(angle, px=0.0, py=0.0):
    """Position, direction and surface normal at the image."""
    fld = fields[angle]
    fld.aim_info = None  # rays aim at the paraxial entrance pupil
    ray, _, _ = trace.trace_base(lens, [px, py], fld, D_NM)
    return ray[-1][0], ray[-2][1], ray[-1][3]


RIM = {"x": ((1.0, 0.0), (-1.0, 0.0)), "y": ((0.0, 1.0), (0.0, -1.0))}


def half_angle_sine(angle, axis):
    """Sine of half the angle between two opposite rim rays."""
    one, other = (landing(angle, *p)[1] for p in RIM[axis])
    return float(np.linalg.norm(one - other) / 2)


def incidence(angle):
    _, direction, normal = landing(angle)
    return float(np.degrees(np.arccos(abs(direction @ normal) / np.linalg.norm(normal))))


data = first_order(lens)
edge = [landing(32, *p)[0] for p in ((0.0, 0.0), *RIM["x"], *RIM["y"])]
out = {
    "f": data.efl,
    "ih": float(data.efl * np.tan(np.radians(HALF_FIELD))),
    "edge": float(max(np.hypot(p[0], p[1]) for p in edge)),
    "k1": 1 / first_order(build(ROWS[0:2])).efl,
    "k2": 1 / first_order(build(ROWS[3:5])).efl,
    "k3": 1 / first_order(build(ROWS[5:7])).efl,
    "k12": 1 / first_order(build(ROWS[0:5])).efl,
    "delta": data.bfl - data.efl,
}
for angle in ANGLES:
    if angle:
        out[f"inc{angle}"] = incidence(angle)
    out[f"nax{angle}"] = half_angle_sine(angle, "x")
    out[f"nay{angle}"] = half_angle_sine(angle, "y")
print(json.dumps(out))
