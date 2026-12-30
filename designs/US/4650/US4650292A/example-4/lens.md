# Camera lens focused by turning a freeform element beside its axis, 4 elements, example 4

- lens: US4650292A/example-4
- source: US4650292A
- example: 4th example, FIG. 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- f_number: 10
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Polaroid that is focused without moving along the axis. Two thin plastic plates have
freeform faces that lie close together and nearly cancel each other. When one plate turns about a
point beside the lens, the pair acts as a weak lens of changing power. This idea was made for
folding instant cameras, where there is no room to move a lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = sum of the coefficients times x^i y^j. The surface has no radius of its own;
  its power is in the terms x^2 and y^2.

## System

- Object at a distance of 16.76 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter 0.1.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1498 | 0.0426 | 1.4917 / 57.4 (acrylic) |  |
| 2 | 0.189 | 0.0856 | air | asphere |
| 3 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) |  |
| 4 | infinity | 0.0122 | air | XY polynomial, turnable element, stop |
| 5 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) | XY polynomial, fixed element |
| 6 | -42.553191 | 0.1073 | air | asphere |
| 7 | 17.415535 | 0.0122 | 1.5905 / 30.9 (polystyrene) | asphere |
| 8 | infinity | 0.6813 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.003E+01 | -6.781E+00 | 1.485E-03 | 1.624E-05 |
| 6 | 0 | -1.434E+00 | -3.274E-02 | -1.099E-04 | -2.97E-07 |
| 7 | 0 | 2.637E+00 | 1.084E+01 | 1.192E-01 | 1.233E-03 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 1.7635E-01 | 3.3621E-01 |
| x^1 y^1 | 8.2193E-02 | 8.3311E-02 |
| x^0 y^2 | 1.7116E-01 | 3.3073E-01 |
| x^3 y^0 | 9.6509E-01 | 9.7725E-01 |
| x^2 y^1 | -1.4963E-01 | -1.7296E-01 |
| x^1 y^2 | 1.4764E+00 | 1.5668E+00 |
| x^0 y^3 | -2.8982E-01 | -2.5311E-01 |
| x^4 y^0 | 8.4407E-02 | -2.6381E+01 |
| x^3 y^1 | -1.4376E+00 | -1.0465E+00 |
| x^2 y^2 | -3.8025E+00 | -5.6745E+01 |
| x^1 y^3 | -4.5028E+00 | -5.7384E+00 |
| x^0 y^4 | 1.4459E-01 | -2.6319E+01 |
| x^5 y^0 | -1.739E+00 | -6.6473E+00 |
| x^4 y^1 | 1.5724E+01 | 1.6305E+01 |
| x^3 y^2 | -9.8287E+01 | -1.0847E+02 |
| x^2 y^3 | -1.5961E+01 | -1.6436E+01 |
| x^1 y^4 | 7.4777E+01 | 5.0115E+01 |
| x^0 y^5 | 2.5328E+01 | 2.2133E+01 |
| x^6 y^0 | 9.6561E-03 | 2.7799E-02 |
| x^5 y^1 | -2.3303E-01 | -2.3307E-01 |
| x^4 y^2 | -1.2419E-02 | 4.2022E-02 |
| x^3 y^3 | 1.3407E-01 | 1.3409E-01 |
| x^2 y^4 | 4.8734E-03 | 5.9314E-02 |
| x^1 y^5 | 5.3554E-02 | 5.3576E-02 |
| x^0 y^6 | 9.963E-04 | 1.9145E-02 |
| x^7 y^0 | 1.1685E-01 | 1.1238E-01 |
| x^6 y^1 | 1.2315E+00 | 1.2325E+00 |
| x^5 y^2 | 1.0226E+01 | 1.0245E+01 |
| x^4 y^3 | 1.5969E-01 | 1.5946E-01 |
| x^3 y^4 | -2.6285E+00 | -2.6229E+00 |
| x^2 y^5 | -2.5506E-01 | -2.5555E-01 |
| x^1 y^6 | -2.7879E+00 | -2.8238E+00 |
| x^0 y^7 | -6.893E-01 | -7.0525E-01 |
| x^8 y^0 |  | 1.2113E-03 |
| x^6 y^2 |  | -4.3173E-05 |
| x^4 y^4 |  | 3.6196E-04 |
| x^2 y^6 |  | 2.894E-04 |
| x^0 y^8 |  | 1.0176E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| scale_focal_length | magnification times object distance, absolute value |  | 0.9843 |  | 0.035 | printed | constructional data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a scale focal length of 1. The camera lens has 125 mm. The object distance
  (16.76) is the middle one the lens was made for.
- "Scale focal length" is the word of the patent for the magnification times the object distance.
  The patent says that it may include the distortion of the middle part of the picture; near the
  axis it comes out 1 to 3 percent smaller here.
- The stop is not in the table. The first polynomial face is taken as the stop. No expected value
  depends on it.
- The patent prints no index. The usual d-line values of acrylic, polystyrene are used.
- Check: rays with an opening of f/12 and fields up to 20 degrees meet within 0.0006 (rms) at the
  printed image distance, with all polynomial terms.
- To focus at infinity the turnable element turns about a point beside the axis, 0.570 inch away for
  the lens of 125 mm. In the scale used here this point lies at y = -0.1158. A turn of about 20.6
  degrees focuses to infinity (calculated); the axis point is then as sharp as here.
- The radii of surfaces 6 and 7 are printed as -0.0235 and 0.05742. These numbers are curvatures:
  with them the image distance follows to 0.0005. The radii here are 1 divided by them.
- The term x^2 y^1 of surface 5 is printed as -0.17296 x 10^-1. The odd terms of the two faces are
  nearly alike in all examples (-0.14963 here on surface 4), and with -0.17296 the picture is a
  little sharper everywhere, so it is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
