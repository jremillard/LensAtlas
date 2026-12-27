"""US7502181B2/example-4: phone lens with even and odd aspheric terms. RayOptics 0.9.12."""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
L1, L2, L3, L5 = (1.472819, 76.6), (1.609211, 27.2), (1.533308, 55.5), (1.511558, 56.0)
FILTER = (1.518249, 64.1)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (3.4295, 1.14508, L1, 2.9127992, -1.8e-02, 1.9e-02, -1.4e-02, -4e-03, -7.6e-04, 8.2e-03, -4.2e-03),
    (-11.9463, 0.0, None, -27.483638, 1.5e-02, -1.3e-02, -1.3e-03, -3.8e-03, 4.5e-04, 1.7e-03, -1.2e-03),
    (0.0, 0.20369, None),  # stop
    (9.1598, 0.65001, L2, 28.0378522, 1.2e-02, -2.1e-02, 1.6e-02, -2.3e-02, -1.3e-02, 2.7e-02, -9.4e-03),
    (3.9645, 1.17969, None, 2.1494882, -7.9e-03, 1.7e-02, -1.6e-02, -9.7e-03, 4.6e-03, 5.6e-03, -2.9e-03),
    (-4.5982, 1.29005, L3, 2.5376019, -1.7e-02, 1.5e-02, 1.2e-03, -5.3e-03, -2.5e-04, 3.1e-03, -1e-03),
    (-2.0212, 0.1, None, -0.6787105, -6.8e-03, 1.1e-02, -2.6e-04, -1.5e-03, -4.9e-04, 3.5e-04, 9.6e-05),
    (4.6211, 0.65121, L2, -1.578685, -1.5e-02, 5.3e-03, -2.3e-03, 5.3e-04, -2.3e-04, 1.1e-04, -1.7e-05),
    (2.3984, 0.49999, None, -0.7150138, -4.9e-02, 2e-02, -3e-03, -8e-04, 2.8e-04, 1.7e-05, -1.1e-05),
    (2.1229, 0.75768, L5, -7.2276111, -3e-02, 5.4e-03, 9.1e-04, 1.2e-04, -3.3e-05, -3.4e-05, 6.9e-06),
    (1.6391, 0.76065, None, -4.723685, -3e-02, 7.7e-03, -1.6e-04, -2.4e-04, -5.2e-05, 1.9e-05, 2.2e-06),
    (0.0, 0.31043, FILTER),
    (0.0, 0.6448, None),
]  # fmt: skip


def build(rows, stop, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(486.1327, 1.0), (D_NM, 1.0), (656.2725, 1.0)], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[i].profile = RadialPolynomial(
                r=radius, cc=conic, coefs=[0.0, 0.0, 0.0, *terms]  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


ANGLE = 15.95
lens = build(ROWS, 3, 2.1534, ANGLE)
out = {"f": focal_length(lens)}
for number, first in enumerate((0, 3, 5, 7, 9), start=1):  # positions in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1, 1.0))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
height = abs(float(ray[-1][0][1]))
out["dist"] = 100 * (height / (out["f"] * math.tan(math.radians(ANGLE))) - 1)
print(json.dumps(out))
