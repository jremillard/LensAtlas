"""US10466442B2/embodiment-4: four-element infrared lens at 940 nm, finite object. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

NM = 940.0
EPD = 3.24 / 2.27

L1 = L3 = L4 = 1.616  # index at 940 nm
L2 = 1.634

ROWS = [  # radius (0 is flat), thickness, index, then K and A4 to A12
    (0.0, 0.018, None),
    (0.0, 0.312, 1.451),
    (0.0, 0.018, None),
    (0.0, 0.396, 1.508),
    (0.0, 0.096, None),
    (1.158, 0.74, L1, -0.98211, 4.6021e-02, -9.2945e-03, 1.8658e-02, 0, 0),
    (-1.008, 0.096, None, -13.406, 2.7576e-01, -1.1648e-01, 4.8126e-02, 0, 0),
    (-0.846, 0.3, L2, -13.123, 5.8041e-01, -3.0638e-01, 9.8237e-02, 1.1202e-01, 0),
    (1.25, 0.319, None, 0.30934, -5.3284e-01, 2.773e+00, -5.788e+00, 4.3819e+00, 0),
    (0.611, 0.3, L3, -3.5495, -8.6162e-02, -3.338e+00, 1.1925e+01, -2.5154e+01, 0),
    (0.543, 0.709, None, -0.22348, -1.1634e+00, -1.8105e+00, 1.3649e+01, -3.9172e+01, 2.9825e-08),
    (-2.847, 0.536, L4, -80.775, -5.3588e-01, 1.9814e+00, -8.0464e+00, 2.3971e+01, -2.9047e+01),
    (-0.966, 0.24, None, -7.0637, -1.0104e+00, 2.4379e+00, -7.214e+00, 1.3214e+01, -1.0494e+01),
]  # fmt: skip


def build(rows, epd, obj=1e10):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=10.1, flds=[0.0, 10.1])
    osp["wvls"] = WvlSpec([(NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = obj
    for i, (radius, thickness, index, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, EPD, obj=720.0))}
for number, first in enumerate((5, 7, 9, 11), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1))
print(json.dumps(out))
