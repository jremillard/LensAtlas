"""US8098441B2/embodiment-12: camera lens, 5 elements, 1 mm, f/5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 8.0
STOP = 4
EPD = 1 / 5.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2183, 0.4778, (1.88815, 40.76)),  # 1
    (0.7498, 0.6328, None),
    (9.5986, 0.9801, (1.81078, 40.88)),
    (0.0, 0.0251, None),  # 4: stop
    (0.0, 1.5696, (1.76651, 40.1)),  # 5
    (-1.5933, 0.1225, None),
    (4.2057, 1.2619, (1.73234, 54.68)),
    (-1.5314, 0.3798, (1.93429, 18.9)),
    (-7.0266, 1.07, None),
    (0.0, 1.5786, (1.51825, 64.14)),  # 10
    (0.0, 0.009732, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 5.7922e-03, 0.0, 9e-03),
}  # fmt: skip


def build(distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
