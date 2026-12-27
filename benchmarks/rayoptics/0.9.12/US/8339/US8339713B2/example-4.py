"""US8339713B2/example-4: 17-element telephoto zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d5, d10, d23, d29
    (56.14, 4.6, 14.71, 3.6, 41.36, 8.52, 39.819051),
    (132.11, 4.88, 6.11, 41.44, 24.57, 7.48, 46.931068),
    (294.25, 5.88, 2.78, 53.94, 2.4, 6.53, 70.894791),
]


def rows(d5, d10, d23, d29):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 29."""
    return [
        (258.8905, 4.4, (1.5168, 64.11)),
        (-258.8904, 0.2, None),
        (72.4673, 2.0, (1.78472, 25.68)),
        (50.2501, 8.2, (1.497, 81.54)),
        (562.3991, d5, None),
        (-509.8829, 1.2, (1.741, 52.67)),
        (19.4327, 3.82, (1.84666, 23.78)),
        (42.4448, 3.4, None),
        (-46.2794, 1.2, (1.804, 46.57)),
        (25460.037, d10, None),
        (0.0, 1.8, None),  # 11, stop
        (66.5953, 3.1, (1.6968, 55.52)),
        (-104.3847, 0.2, None),
        (49.3992, 3.1, (1.6968, 55.52)),
        (113.9473, 0.7, None),
        (41.9307, 4.8, (1.497, 81.54)),
        (-61.1741, 1.2, (1.90366, 31.27)),
        (38.7947, 0.2, None),
        (26.214, 4.6, (1.48749, 70.4)),
        (-284.9611, 12.28, None),
        (454.0768, 1.0, (1.741, 52.67)),
        (16.3073, 2.13, (1.90366, 31.27)),
        (28.3236, d23, None),
        (47.4889, 4.5, (1.68893, 31.07)),
        (-33.4264, 1.0, (1.74397, 44.85)),
        (-75.4536, 4.03, None),
        (-26.4241, 4.0, (1.48749, 70.4)),
        (-15.737, 1.0, (1.801, 34.96)),
        (-37.0102, d29, None),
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
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 11:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{i}"] = fod.efl
    out[f"bf_{i}"] = fod.bfl
    if i == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
