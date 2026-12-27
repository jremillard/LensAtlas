"""US8405918B2/embodiment-2: compact zoom lens at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.15, 3.03, 39.24, 15.331, 4.096, 2.991),
    2: (10.47, 4.32, 20.49, 5.77, 9.719, 2.383),
    3: (21.3, 6.83, 10.24, 0.7, 19.557, 2.161),
}


def rows(d4, d10, d12):
    """Radius (0 is flat), thickness, glass, then K and A4 to A10."""
    return [
        (-380.913, 0.6, (1.618, 63.4)),
        (6.1919, 2.0, None),
        (10.3116, 1.52, (1.63219, 23.0), -1.0, -2.47446e-04, -6e-06, 1.077737e-07, -6.25208e-09),
        (16.8852, d4, None, -1.0, -5.13693e-04, -7e-06, 2.075475e-08, -6.430719e-09),
        (0.0, -0.3, None),
        (5.2099, 2.409, (1.88047, 40.1)),
        (-7.0047, 0.7, (1.75211, 25.1)),
        (6.6469, 0.75, None),
        (6.7227, 0.603, (1.5247, 56.2), -1.0, -6.36161e-03, -6.21333e-04, 5.5e-05, -5e-06),
        (5.9704, d10, None, -1.0, -2.74547e-03, -3.86644e-04, 5.9e-05, -1e-06),
        (41.7827, 1.6, (1.5247, 56.2), -1.0, 6.09391e-04, -1.41841e-04, 1e-05, -1.990406e-07),
        (-12.1076, d12, None, -1.0, 1.32434e-03, -2.00129e-04, 1.3e-05, -2.541522e-07),
        (0.0, 0.1, (1.45847, 67.8)),
        (0.0, 0.0, None),
        (0.0, 0.5, (1.56883, 56.0)),
        (0.0, 0.6, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 5:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for position, (f, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), f / f_number, angle)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
