"""US6671103B2/embodiment-1: compact camera zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

POSITIONS = {  # entrance pupil diameter, half field, d4, d5, d6, d9, d10, d11, d12, d13, d17
    1: (2.326389, 34.2, 17.15, 0.8, 2.24, 1.2, 3.05, 0.6, 1.8, 3.44, 4.355),
    2: (3.34026, 19.0, 5.3, 0.8, 2.24, 1.2, 2.77, 0.6, 1.8, 11.72, 4.355),
    3: (3.82, 13.4, 1.12, 0.8, 2.24, 1.2, 2.5, 0.6, 1.8, 19.99, 4.355),
}
ASPHERES = {  # K, A4, A6, A8, A10
    2: (-1.3, 3.91358e-04, 2.47171e-07, -3.57102e-08, 4.67101e-10),
    6: (0.00685202, -2.8348e-04, 3.56671e-06, -1.2228e-06, 4.61961e-08),
}


def build(position):
    epd, angle, d4, d5, d6, d9, d10, d11, d12, d13, d17 = POSITIONS[position]
    rows = [  # radius (0 is flat), thickness, (index, Abbe number)
        (95.655, 1.5, (1.80238, 40.8)),
        (5.705, 2.18, None),
        (10.647, 2.05, (1.846659, 23.8)),
        (31.989, d4, None),
        (0.0, d5, None),  # stop
        (6.035, d6, (1.7433, 49.2)),
        (-14.355, 0.7, (1.674788, 34.4)),
        (5.311, 0.68, None),
        (24.734, d9, (1.847, 23.8)),
        (-6224.56, d10, None),
        (19.837, d11, (1.846659, 23.8)),
        (9.564, d12, (1.48749, 70.2)),
        (-23.098, d13, None),
        (16.0, 1.65, (1.487, 70.4)),
        (-383.541, 1.5, None),
        (0.0, 3.1, (1.51633, 64.2)),
        (0.0, d17, None),
    ]
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, 0.7 * angle, angle])
    osp["wvls"] = WvlSpec([(486.1327, 1.0), (587.5618, 1.0), (656.2725, 1.0)], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 5:
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[i].profile = EvenPolynomial(r=radius, cc=conic, coefs=[0.0, *terms])  # from r^2
    opm.update_model()
    return opm


print(json.dumps({f"f_{p}": build(p)["analysis_results"]["parax_data"].fod.efl for p in POSITIONS}))
