"""US9250425B2/embodiment-5: zoom lens at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17
    1: (18.55, 3.54, 39.0, 32.393, 4.492, 2.414, 1.837),
    2: (31.497, 4.55, 24.58, 16.516, 3.046, 1.5, 20.075),
    3: (53.4, 5.72, 14.86, 1.2, 3.427, 3.606, 32.903),
}


def rows(d6, d11, d14, d17):
    """Radius (0 is flat), thickness, glass, then K and A4 to A8."""
    return [
        (42.748, 1.2, (1.72916, 54.67)),
        (16.379, 9.667, None),
        (410.696, 1.2, (1.58313, 59.39), 0.0, 5.92e-05, -1.71e-07, 3.83e-10),
        (22.268, 3.91, None, 0.0, 5.31e-05, -1.29e-07, 3.55e-11),
        (24.505, 3.634, (1.8061, 33.23)),
        (54.109, d6, None),
        (17.762, 3.634, (1.6935, 53.19), 0.0, -3.23e-05, 2.98e-08, 2.34e-10),
        (-70.577, 0.15, None, 0.0, -4.14e-06, 2.42e-07, -8.37e-10),
        (34.349, 0.8, (1.68893, 31.08)),
        (18.713, 2.3, None),
        (0.0, d11, None),
        (112.977, 1.0, (1.68893, 31.08), 0.0, -6.4e-05, 1.83e-07, -1.55e-09),
        (15.224, 5.0, (1.497, 81.61)),
        (-15.224, d14, None),
        (-92.748, 1.845, (1.84666, 23.78)),
        (-17.079, 1.0, (1.80611, 40.73)),
        (28.658, d17, None),
        (599.698, 2.323, (1.72916, 54.68)),
        (-51.416, 1.0, (1.8, 29.84)),
        (-207.675, 18.0, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 3.2, None),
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
        if i == 11:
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
for position, (f, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), f / f_number, angle)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
