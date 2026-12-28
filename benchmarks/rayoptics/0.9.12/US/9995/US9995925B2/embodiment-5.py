"""US9995925B2/embodiment-5: three-element lens at three stop distances. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {1: (43.74, 10.0), 2: (37.62, 20.0), 3: (33.62, 26.0)}  # half field, d1


def rows(d1):
    """Radius (0 is flat), thickness, glass, then K and A4 to A12."""
    return [
        (0.0, d1, None),
        (157.671, 17.71, (1.816, 46.6)),
        (-44.74, 3.0, None),
        (-37.87, 4.0, (1.84666, 23.8)),
        (-71.835, 0.15, None),
        (245.302, 19.82, (1.53156, 55.8), 0.0, -6.54253e-06, 1.40751e-08, -2.07698e-11, 1.41217e-14, -3.58207e-18),
        (-50.0, 30.6, None),
    ]  # fmt: skip


def build(table, angle):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=45.0 / 12.86)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(table, start=1):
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


out = {}
for position, (angle, d1) in POSITIONS.items():
    lens = build(rows(d1), angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{position}"] = fod.efl
    out[f"bf_{position}"] = fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
